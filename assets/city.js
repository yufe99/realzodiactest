/* Cosmic City Match quiz: birthday sign + 18 lifestyle questions.
   Free result reveals the #1 city and match score; the full Top 5 with
   six-dimension breakdown is in the Full Report / Pro (server-checked). */
(function(){
"use strict";
var R=window.RZT,esc=R.esc;
var box=document.querySelector("[data-city-quiz]"); if(!box)return;
var out=box.querySelector("[data-quiz-out]");
var DIM_LABELS={pace:"Pace",outdoor:"Outdoors",career_ambition:"Career",nightlife:"Culture",budget_flex:"Budget",liberal:"Values"};
var data=null,sign=null,answers={},step=0,flat=[];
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
    '<p class="small">Free: your #1 city and match score. The full Top 5, six-dimension breakdown, and your personalised city story are in the Full Report ($6.99 one-time) or Pro.</p>';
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
function renderQuestion(){
  if(step>=flat.length){renderResults();return;}
  var item=flat[step];
  out.innerHTML='<div class="small">'+esc(item.label)+" · Question "+(step+1)+" of "+flat.length+'</div>'+
    '<div class="progress"><i style="width:'+Math.round(step/flat.length*100)+'%"></i></div>'+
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
function scoreCities(){
  var profile={},zodiac=data.zodiacs.filter(function(z){return z.sign===sign.name;})[0];
  data.dimensions.forEach(function(dim){
    var vals=(answers[dim.id]||[]).filter(function(v){return typeof v==="number";});
    profile[dim.id]=vals.reduce(function(a,b){return a+b;},0)/vals.length;
  });
  var keys=Object.keys(DIM_LABELS);
  var scored=data.cities.map(function(city){
    var total=0,breakdown={};
    keys.forEach(function(k){
      var blended=profile[k]*0.6+(zodiac.traits[k]||3)*0.4;
      var sim=5-Math.abs(blended-city.scores[k]);
      breakdown[k]=Math.round(sim/5*100);
      total+=sim;
    });
    return{city:city,score:Math.round(total/(keys.length*5)*100),breakdown:breakdown};
  }).sort(function(a,b){return b.score-a.score;});
  return{profile:profile,top:scored.slice(0,5)};
}
function renderResults(){
  var res=scoreCities(),top=res.top,first=top[0];
  var hook=(data.hooks[first.city.name]||{});
  var hookText=(res.profile.pace>3.2||res.profile.career_ambition>3.2)?hook.fast:hook.slow;
  try{localStorage.setItem("rzt_city",JSON.stringify({sign:sign.slug,
    top:top.map(function(t){return{name:t.city.name,state:t.city.state,score:t.score,breakdown:t.breakdown,desc:t.city.desc,vibe:t.city.vibe,stats:t.city.stats};}),
    profile:res.profile}));}catch(e){}
  var locked=top.slice(1).map(function(t,i){
    return '<div class="card locked" style="margin:12px 0"><div class="blur"><h3>#'+(i+2)+" "+esc(t.city.name)+", "+esc(t.city.state)+" — "+t.score+'% match</h3><p>'+esc(t.city.desc)+"</p></div>"+
      '<div class="lock-note">#'+(i+2)+" · "+esc(t.city.name.charAt(0))+'···· · '+t.score+'% — unlock the full Top 5</div></div>';
  }).join("");
  out.innerHTML='<p class="small" style="text-align:center;letter-spacing:.1em;text-transform:uppercase">Your #1 Cosmic City Match</p>'+
    '<div class="score-ring"><b>'+first.score+'</b><span>% match</span></div>'+
    '<h3 style="text-align:center;font-size:34px">'+esc(first.city.name)+", "+esc(first.city.state)+"</h3>"+
    '<p style="text-align:center" class="small">'+esc(first.city.vibe.join(" · "))+" · Cost: "+esc(first.city.stats.cost)+" · Climate: "+esc(first.city.stats.climate)+" · Population: "+esc(first.city.stats.pop)+"</p>"+
    "<p>"+esc(first.city.desc)+"</p>"+(hookText?"<p>"+esc(hookText)+"</p>":"")+
    "<p>For a "+sign.name+" ("+sign.element+", "+sign.keywords+"), this city fits because it rewards "+sign.gift+" — while giving your shadow side ("+sign.shadow+") less room to run the show.</p>"+
    locked+
    '<div class="card"><h3>See your full Top 5</h3><p>The complete ranking with your six-dimension breakdown (pace, outdoors, career, culture, budget, values) and a personalised story for each city is in the <strong>Full Report — $6.99 one-time</strong>, which also includes your compatibility deep reading and birth-chart deep reading. Pro Monthly ($4.99/month) includes 3 full city reports a month; Pro Yearly ($39/year) is unlimited (fair use 100/month).</p>'+
    '<p><button class="btn" data-plan="report">Get the Full Report — $6.99</button> <a class="btn ghost" href="/pricing/">Compare Pro plans</a></p>'+
    '<div data-checkout-msg></div>'+
    '<p><button class="btn ghost" data-city-pro>Already Pro? Reveal my Top 5</button></p><div class="deep-out"></div></div>'+
    '<p><button class="btn ghost" data-restart>Retake the quiz</button> <a class="btn ghost" href="/'+sign.slug+'-city/">Best cities for '+sign.name+"</a></p>"+
    '<p class="small">Scoring: your 18 answers (60%) blended with your sign\'s traits (40%) across six dimensions, matched against 30 US cities. For entertainment and relocation daydreaming.</p>';
  /* rebind checkout button injected after app.js ran */
  var buyBtn=out.querySelector('[data-plan="report"]');
  buyBtn.addEventListener("click",function(){
    buyBtn.disabled=true;buyBtn.textContent="Opening checkout…";
    fetch("/api/waffo/checkout",{method:"POST",headers:{"content-type":"application/json"},
      body:JSON.stringify({plan:"report",report:R.reportSnapshot()})})
    .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
    .then(function(res2){
      if(res2.ok&&res2.j.checkout_url){location.href=res2.j.checkout_url;return;}
      buyBtn.disabled=false;buyBtn.textContent="Get the Full Report — $6.99";
      out.querySelector("[data-checkout-msg]").innerHTML='<div class="notice">Checkout could not be opened just now — please try again in a moment. Your free #1 match above is saved on this device. Questions: hello@realzodiactest.com</div>';
    }).catch(function(){buyBtn.disabled=false;});
  });
  var proBtn=out.querySelector("[data-city-pro]");
  proBtn.addEventListener("click",function(){
    var dout=out.querySelector(".deep-out");proBtn.disabled=true;
    fetch("/api/usage/consume",{method:"POST",headers:{"content-type":"application/json"},
      body:JSON.stringify({type:"city",top:top.map(function(t){return{name:t.city.name,state:t.city.state,score:t.score,breakdown:t.breakdown};}),sign:sign.slug})})
    .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
    .then(function(res2){
      proBtn.disabled=false;
      if(res2.ok&&res2.j.html){dout.innerHTML='<div class="card">'+res2.j.html+"</div>";return;}
      dout.innerHTML='<div class="notice">Full city reports are included in <a href="/pricing/">Pro Monthly $4.99/month (3/month), Pro Yearly $39/year (unlimited, fair use 100/month), or the one-time Full Report $6.99</a>.'+
        (res2.j.error==="auth_required"?' <a href="/api/auth/google/start?returnTo=/zodiac-city-match/">Sign in with Google</a> first.':"")+"</div>";
    }).catch(function(){proBtn.disabled=false;});
  });
  out.querySelector("[data-restart]").addEventListener("click",renderStart);
  out.scrollIntoView({behavior:"smooth",block:"start"});
}
})();
