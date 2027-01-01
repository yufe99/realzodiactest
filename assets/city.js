/* Cosmic City Match quiz: birthday sign + 18 lifestyle questions.
   Top 3 total: free reveal is #3 only; #1 best + #2 are server-held
   until the Full Report / Pro entitlement resolves them. */
(function(){
"use strict";
var R=window.RZT,esc=R.esc;
var box=document.querySelector("[data-city-quiz]"); if(!box)return;
var out=box.querySelector("[data-quiz-out]");
var DIM_LABELS={pace:"Pace",outdoor:"Outdoors",career_ambition:"Career",nightlife:"Culture",budget_flex:"Budget",liberal:"Values"};
var data=null,sign=null,answers={},step=0,flat=[];
try{var _old=JSON.parse(localStorage.getItem("rzt_city")||"null");if(_old&&_old.top)localStorage.removeItem("rzt_city");}catch(e){}
fetch("/assets/city-quiz.json").then(function(r){return r.json();}).then(function(d){
  data=d;
  d.dimensions.forEach(function(dim){dim.questions.forEach(function(q){flat.push({dim:dim.id,label:dim.label,q:q});});});
  renderStart();
}).catch(function(){out.innerHTML='<div class="notice err">Could not load the quiz — please refresh.</div>';});

function signFromDate(month,day){
  var md=month*100+day;
  var ranges=[[321,419,"aries"],[420,520,"taurus"],[521,620,"gemini"],[621,722,"cancer"],[723,822,"leo"],[823,922,"virgo"],[923,1022,"libra"],[1023,1121,"scorpio"],[1122,1221,"sagittarius"],[1222,1231,"capricorn"],[101,119,"capricorn"],[120,218,"aquarius"]];
  for(var i=0;i<ranges.length;i++)if(md>=ranges[i][0]&&md<=ranges[i][1])return R.bySlug[ranges[i][2]];
  return R.bySlug.pisces;
}
function renderStart(){
  out.innerHTML='<div class="grid2"><div><label for="cq-month">Birth month</label><select id="cq-month">'+
    ["January","February","March","April","May","June","July","August","September","October","November","December"].map(function(m,i){return '<option value="'+(i+1)+'">'+m+"</option>";}).join("")+
    '</select></div><div><label for="cq-day">Birth day</label><input id="cq-day" type="number" min="1" max="31" placeholder="e.g. 14"></div></div>'+
    '<div data-sign-reveal style="margin:14px 0"></div>'+
    '<button class="btn" data-start disabled>Start the 18-question quiz</button>'+
    '<p class="small">Free: your #3 city and match score. Your #1 best match and #2 runner-up, with six-dimension breakdown and personalised city story, are in the Full Report ($6.99 one-time) or Pro.</p>';
  var month=out.querySelector("#cq-month"),day=out.querySelector("#cq-day"),
      reveal=out.querySelector("[data-sign-reveal]"),start=out.querySelector("[data-start]");
  function update(){
    var d=parseInt(day.value,10);
    if(!d||d<1||d>31){reveal.innerHTML="";start.disabled=true;return;}
    sign=signFromDate(parseInt(month.value,10),d);
    reveal.innerHTML='<p class="serif" style="font-size:26px">'+sign.glyph+" You are a "+sign.name+'</p><p class="small">'+sign.dates+" · "+sign.element+" · "+sign.keywords+'. Born on a cusp day? Check your exact sign with the <a href="/zodiac-sign-calculator/">zodiac sign calculator</a>.</p>';
    start.disabled=false;
  }
  month.addEventListener("change",update);day.addEventListener("input",update);
  start.addEventListener("click",function(){step=0;answers={};renderQuestion();});
}
var FEEDBACK={
  pace:"Pace noted — your ideal Tuesday is coming into focus ✦",
  outdoor:"Climate and outdoors logged. Some cities just quietly left your list.",
  career_ambition:"Ambition calibrated. The ladder-climbers and lifestyle-first cities are sorting themselves out.",
  nightlife:"Culture taste recorded — your future Friday nights thank you.",
  budget_flex:"Budget honesty noted. That answer moves rankings more than any other.",
  liberal:"Values in. One last stretch — your city is almost named."};
function microFeedback(){
  if(step===0||step%3!==0)return "";
  var prev=flat[step-1];
  var msg=FEEDBACK[prev.dim]||"";
  if(step===flat.length-3)msg="Almost there — three questions between you and your city ✦";
  return msg?'<p class="small" style="color:var(--wine);font-weight:600" aria-live="polite">'+esc(msg)+"</p>":"";
}
function renderQuestion(){
  if(step>=flat.length){renderResults();return;}
  var item=flat[step];
  var pct=Math.round(step/flat.length*100);
  out.innerHTML='<div class="small">'+esc(item.label)+" · Question "+(step+1)+" of "+flat.length+" · "+pct+'% there</div>'+
    '<div class="progress" role="progressbar" aria-valuenow="'+pct+'" aria-valuemin="0" aria-valuemax="100" aria-label="Quiz progress"><i style="width:'+pct+'%"></i></div>'+
    microFeedback()+
    '<h3 style="margin-top:6px">'+esc(item.q.text)+"</h3>"+
    item.q.options.map(function(o,i){return '<button class="quiz-opt" data-opt="'+i+'">'+esc(o.text)+"</button>";}).join("")+
    (step>0?'<button class="btn ghost" data-back>Back</button>':"");
  out.querySelectorAll("[data-opt]").forEach(function(b){
    b.addEventListener("click",function(){
      var score=item.q.options[+b.getAttribute("data-opt")].score;
      answers[item.dim]=answers[item.dim]||[];
      answers[item.dim][flat.slice(0,step+1).filter(function(f){return f.dim===item.dim;}).length-1]=score;
      step++;renderQuestion();
    });
  });
  var back=out.querySelector("[data-back]");
  if(back)back.addEventListener("click",function(){step--;renderQuestion();});
}
/* Scoring is server-side (/api/city-quiz/score): the client only ever
   receives the free #3 city. #1 (best) and #2 names/scores/breakdowns
   stay on the server until a paid report / Pro entitlement resolves them. */
function renderResults(){
  out.innerHTML='<p class="small" style="text-align:center">Matching you against 30 US cities…</p>';
  fetch("/api/city-quiz/score",{method:"POST",headers:{"content-type":"application/json"},
    body:JSON.stringify({sign:sign.slug,answers:answers})})
  .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
  .then(function(res){
    if(!res.ok||!res.j.free){throw new Error("score_failed");}
    renderFreeResult(res.j);
  }).catch(function(){
    out.innerHTML='<div class="notice err">Your result could not be calculated just now — please try again in a moment.</div>'+
      '<p><button class="btn ghost" data-restart>Retake the quiz</button></p>';
    out.querySelector("[data-restart]").addEventListener("click",renderStart);
  });
}
function renderFreeResult(result){
  var free=result.free,resultId=result.result_id;
  try{localStorage.setItem("rzt_city",JSON.stringify({sign:sign.slug,result_id:resultId,
    free:{rank:3,name:free.name,state:free.state,score:free.score}}));}catch(e){}
  var locked=[1,2].map(function(rank){
    return '<div class="card locked" style="margin:12px 0"><div class="lock-note" style="position:static;transform:none">'+
      (rank===1?"🔒 #1 · Your best match — locked":"🔒 #2 · Your runner-up — locked")+
      '<br><span class="small">Name, score and six-dimension breakdown unlock with the Full Report ($6.99) or Pro.</span></div></div>';
  }).join("");
  out.innerHTML='<p class="small" style="text-align:center;letter-spacing:.1em;text-transform:uppercase">Your #3 Cosmic City Match — free reveal</p>'+
    '<div class="score-ring"><b>'+free.score+'</b><span>% match</span></div>'+
    '<h3 style="text-align:center;font-size:34px">#3 '+esc(free.name)+", "+esc(free.state)+"</h3>"+
    '<p style="text-align:center" class="small">'+esc(free.vibe.join(" · "))+" · Cost: "+esc(free.stats.cost)+" · Climate: "+esc(free.stats.climate)+" · Population: "+esc(free.stats.pop)+"</p>"+
    "<p>"+esc(free.desc)+"</p>"+(free.hook?"<p>"+esc(free.hook)+"</p>":"")+
    "<p>For a "+sign.name+" ("+sign.element+", "+sign.keywords+"), even your #3 city fits because it rewards "+sign.gift+" — while giving your shadow side ("+sign.shadow+") less room to run the show. Two cities scored higher for you.</p>"+
    locked+
    '<div class="card"><h3>Before you fall for '+esc(free.name)+'</h3>'+
    '<p>A match score will not pay the deposit. If '+esc(free.name)+' is suddenly on your shortlist, '+
    '<a href="https://citycost.app/relocation-cost-calculator">price the actual move on CityCost</a> — truck, deposits, lease overlap, the lot — '+
    'and for a second opinion from a completely different angle, <a href="https://mbticity.com/quiz/">see which city your personality type picks</a>. '+
    'When your sign and your type point at the same place, pay attention.</p></div>'+
    '<div class="card"><h3>Share your city match</h3>'+
    '<p data-share-text>\u201cI\'m a '+sign.name+' and my #3 city is '+esc(free.name)+' — my #1 best match is still locked\u201d — '+free.score+'% match. '+
    'Make a share card image, copy the text, or send it straight to a friend.</p>'+
    '<p><button class="btn" data-share-card>Create my share card image</button> '+
    '<button class="btn ghost" data-copy-share>Copy share text</button> '+
    '<button class="btn ghost" data-native-share>Share\u2026</button></p>'+
    '<div data-share-out aria-live="polite"></div></div>'+
    '<div class="card"><h3>Inside the Full Report — chapter preview</h3>'+
    '<p class="small">A preview of the contents only; the readings themselves unlock with the report.</p><ol>'+
    '<li><strong>Your city Top 3, ranked</strong> — #1 best match, #2 runner-up and your free #3, with match scores</li>'+
    '<li><strong>Six-dimension breakdown</strong> — pace, outdoors, career, culture, budget and values for each city</li>'+
    '<li><strong>Why each city fits you</strong> — a personalised story per city, from your answers and your sign</li>'+
    '<li><strong>Compatibility deep reading</strong> — love, communication, conflict and advice for your pair</li>'+
    '<li><strong>Birth-chart deep reading</strong> — your placements interpreted as one story</li></ol>'+
    '<p class="small">Your #3 city and match score above are free and stay free. The Full Report ($6.99 one-time) unlocks #1 and #2 plus the chapters above; Pro Monthly ($9.99/month) and Pro Yearly ($39/year) include them repeatedly.</p></div>'+
    '<div class="card"><h3>Save your results</h3>'+
    '<p>Leave your email and we will store your free result summary — '+sign.name+', #3 city '+esc(free.name)+', '+free.score+'% match — in our system so it can be retrieved for you later. '+
    'We do not sell your data. Tick the box only if you also want occasional astrology emails; leave it unticked and we simply keep the summary on file. '+
    'See our <a href="/privacy/">Privacy Policy</a>.</p>'+
    '<label for="cq-save-email">Email</label><input id="cq-save-email" type="email" autocomplete="email" placeholder="you@example.com">'+
    '<input type="text" data-honeypot tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true">'+
    '<label style="font-weight:400"><input type="checkbox" data-opt-in style="width:auto;min-height:0"> Also email me occasional astrology tips and new tools (optional)</label>'+
    '<p><button class="btn" data-save-results>Save my results</button></p>'+
    '<div data-save-out aria-live="polite"></div></div>'+
    '<div class="card"><h3>Unlock your #1 best match</h3><p>Your complete Top 3 ranking — #1 best match and #2 runner-up with the six-dimension breakdown (pace, outdoors, career, culture, budget, values) and a personalised story for each city — is in the <strong>Full Report — $6.99 one-time</strong>, which also includes your compatibility deep reading and birth-chart deep reading. Pro Monthly ($9.99/month) includes 3 full city reports a month; Pro Yearly ($39/year) is unlimited (fair use 100/month).</p>'+
    '<p><button class="btn" data-plan="report">Get the Full Report — $6.99</button> <a class="btn ghost" href="/pricing/">Compare Pro plans</a></p>'+
    '<div data-checkout-msg></div>'+
    '<p><button class="btn ghost" data-city-pro>Already Pro? Reveal my Top 3</button></p><div class="deep-out"></div></div>'+
    '<p><button class="btn ghost" data-restart>Retake the quiz</button> <a class="btn ghost" href="/'+sign.slug+'-city/">Best cities for '+sign.name+"</a></p>"+
    '<p class="small">Scoring: your 18 answers (60%) blended with your sign\'s traits (40%) across six dimensions, matched against 30 US cities, calculated on our server. For entertainment and relocation daydreaming.</p>';
  var buyBtn=out.querySelector('[data-plan="report"]');
  buyBtn.addEventListener("click",function(){
    buyBtn.disabled=true;buyBtn.textContent="Opening checkout…";
    fetch("/api/waffo/checkout",{method:"POST",headers:{"content-type":"application/json"},
      body:JSON.stringify({plan:"report",report:R.reportSnapshot()})})
    .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
    .then(function(res2){
      if(res2.ok&&res2.j.checkout_url){location.href=res2.j.checkout_url;return;}
      buyBtn.disabled=false;buyBtn.textContent="Get the Full Report — $6.99";
      out.querySelector("[data-checkout-msg]").innerHTML='<div class="notice">Checkout could not be opened just now — please try again in a moment. Your free #3 match above is saved on this device. Questions: hello@realzodiactest.com</div>';
    }).catch(function(){buyBtn.disabled=false;});
  });
  var proBtn=out.querySelector("[data-city-pro]");
  proBtn.addEventListener("click",function(){
    var dout=out.querySelector(".deep-out");proBtn.disabled=true;
    fetch("/api/usage/consume",{method:"POST",headers:{"content-type":"application/json"},
      body:JSON.stringify({type:"city",result_id:resultId})})
    .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
    .then(function(res2){
      proBtn.disabled=false;
      if(res2.ok&&res2.j.html){dout.innerHTML='<div class="card">'+res2.j.html+"</div>";return;}
      dout.innerHTML='<div class="notice">Full city reports are included in <a href="/pricing/">Pro Monthly $9.99/month (3/month), Pro Yearly $39/year (unlimited, fair use 100/month), or the one-time Full Report $6.99</a>.'+
        (res2.j.error==="auth_required"?' <a href="/api/auth/google/start?returnTo=/zodiac-city-match/">Sign in with Google</a> first.':"")+"</div>";
    }).catch(function(){proBtn.disabled=false;});
  });
  out.querySelector("[data-restart]").addEventListener("click",renderStart);
  bindShareAndSave(free);
  out.scrollIntoView({behavior:"smooth",block:"start"});
}
function shareText(free){
  return "I'm a "+sign.name+" and my #3 city is "+free.name+", "+free.state+
    " ("+free.score+"% match) — my #1 best match is still locked. Find yours free at realzodiactest.com/zodiac-city-match/";
}
function drawShareCard(free){
  var c=document.createElement("canvas");c.width=1080;c.height=1350;
  var x=c.getContext("2d");
  var g=x.createLinearGradient(0,0,1080,1350);
  g.addColorStop(0,"#2a1245");g.addColorStop(.55,"#4a2266");g.addColorStop(1,"#8e4a7a");
  x.fillStyle=g;x.fillRect(0,0,1080,1350);
  var seed=42;
  for(var i=0;i<140;i++){seed=(seed*1103515245+12345)%2147483648;
    var sx=seed%1080;seed=(seed*1103515245+12345)%2147483648;var sy=seed%1350;
    x.fillStyle="rgba(255,255,255,"+(0.25+(seed%60)/100)+")";
    x.beginPath();x.arc(sx,sy,1+(seed%3),0,7);x.fill();}
  x.textAlign="center";x.fillStyle="#f4c6de";
  x.font="600 44px Georgia,serif";x.fillText("\u2726 RealZodiacTest \u2726",540,150);
  x.font="160px Georgia,serif";x.fillStyle="#ffffff";x.fillText(sign.glyph,540,380);
  x.font="italic 54px Georgia,serif";x.fillStyle="#efe3fa";
  x.fillText("I'm a "+sign.name+" and my #3 city is",540,500);
  x.font="700 96px Georgia,serif";x.fillStyle="#ffffff";
  var cityLine=free.name+", "+free.state;
  while(x.measureText(cityLine).width>940&&x.font.indexOf("96px")>-1){x.font="700 76px Georgia,serif";}
  x.fillText(cityLine,540,640);
  x.beginPath();x.arc(540,830,120,0,7);x.strokeStyle="#f4c6de";x.lineWidth=5;x.stroke();
  x.font="700 84px Georgia,serif";x.fillText(free.score+"%",540,855);
  x.font="30px Georgia,serif";x.fillStyle="#f4c6de";x.fillText("MATCH · #1 STILL LOCKED",540,905);
  x.font="38px Georgia,serif";x.fillStyle="#efe3fa";
  x.fillText(free.vibe.slice(0,3).join(" \u00b7 "),540,1080);
  x.font="34px Georgia,serif";x.fillStyle="#ffffff";
  x.fillText("Find yours free: realzodiactest.com/zodiac-city-match",540,1240);
  return c;
}
function bindShareAndSave(free){
  var shareOut=out.querySelector("[data-share-out]");
  var cardBtn=out.querySelector("[data-share-card]");
  cardBtn.addEventListener("click",function(){
    var canvas=drawShareCard(free);
    var url=canvas.toDataURL("image/png");
    shareOut.innerHTML='<p><img loading="lazy" decoding="async" alt="Share card: '+esc(shareText(free))+'" src="'+url+'" style="max-width:320px;width:100%;border-radius:16px"></p>'+
      '<p><a class="btn" download="my-zodiac-city-'+sign.slug+'.png" href="'+url+'">Download share card (PNG)</a></p>'+
      '<p class="small">Post it anywhere — the card carries your sign, #3 city and score, nothing else.</p>';
  });
  out.querySelector("[data-copy-share]").addEventListener("click",function(){
    var text=shareText(free);
    function done(){shareOut.innerHTML='<p class="small ok">Copied: \u201c'+esc(text)+'\u201d</p>';}
    if(navigator.clipboard&&navigator.clipboard.writeText){
      navigator.clipboard.writeText(text).then(done,function(){fallback();});
    }else fallback();
    function fallback(){
      var ta=document.createElement("textarea");ta.value=text;document.body.appendChild(ta);
      ta.select();try{document.execCommand("copy");}catch(e){}
      document.body.removeChild(ta);done();
    }
  });
  out.querySelector("[data-native-share]").addEventListener("click",function(){
    var text=shareText(free);
    var canvas=drawShareCard(free);
    function shareTextOnly(){
      if(navigator.share){navigator.share({title:"My zodiac city match",text:text,url:"https://realzodiactest.com/zodiac-city-match/"}).catch(function(){});}
      else shareOut.innerHTML='<p class="small">Sharing is not available in this browser — use \u201cCopy share text\u201d or download the card image instead.</p>';
    }
    if(canvas.toBlob&&navigator.canShare){
      canvas.toBlob(function(blob){
        if(!blob){shareTextOnly();return;}
        var file=new File([blob],"my-zodiac-city-"+sign.slug+".png",{type:"image/png"});
        if(navigator.canShare({files:[file]})){
          navigator.share({title:"My zodiac city match",text:text,files:[file]}).catch(function(){});
        }else shareTextOnly();
      },"image/png");
    }else shareTextOnly();
  });
  var saveBtn=out.querySelector("[data-save-results]");
  saveBtn.addEventListener("click",function(){
    var email=out.querySelector("#cq-save-email").value.trim();
    var saveOut=out.querySelector("[data-save-out]");
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)){
      saveOut.innerHTML='<div class="notice err">Please enter a valid email so we can store your result against it.</div>';return;
    }
    saveBtn.disabled=true;saveBtn.textContent="Saving\u2026";
    fetch("/api/leads/save-results",{method:"POST",headers:{"content-type":"application/json"},
      body:JSON.stringify({email:email,sign:sign.slug,city:free.name,state:free.state,
        score:free.score,opt_in:out.querySelector("[data-opt-in]").checked,
        website:out.querySelector("[data-honeypot]").value})})
    .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
    .then(function(res){
      saveBtn.disabled=false;saveBtn.textContent="Save my results";
      if(res.ok&&res.j.saved){
        saveOut.innerHTML='<div class="notice ok">Saved \u2713 Your '+sign.name+' #3 result ('+esc(free.name)+', '+free.score+'%) is stored against '+esc(email)+'. '+
          (res.j.opt_in?"You also opted in to occasional astrology emails — thank you.":"No marketing emails will be sent; the summary is simply on file.")+
          ' To retrieve or delete it, email hello@realzodiactest.com.</div>';
      }else{
        saveOut.innerHTML='<div class="notice err">That could not be saved just now — please try again in a moment, or email hello@realzodiactest.com and we will keep your result on file manually.</div>';
      }
    }).catch(function(){
      saveBtn.disabled=false;saveBtn.textContent="Save my results";
      saveOut.innerHTML='<div class="notice err">Network hiccup — your result is still on screen above. Please try saving again.</div>';
    });
  });
}
})();
