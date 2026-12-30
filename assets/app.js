/* RealZodiacTest app: starfield, compatibility calculator, account slot,
   checkout buttons, deep-reading unlock. Scoring mirrors score.py exactly. */
(function(){
"use strict";
var SIGNS=[{"slug": "aries", "name": "Aries", "glyph": "\u2648", "dates": "Mar 21 \u2013 Apr 19", "element": "Fire", "mode": "Cardinal", "ruler": "Mars", "keywords": "bold, direct, pioneering", "gift": "igniting momentum where everyone else is still hesitating", "shadow": "impatience that turns small delays into personal insults"}, {"slug": "taurus", "name": "Taurus", "glyph": "\u2649", "dates": "Apr 20 \u2013 May 20", "element": "Earth", "mode": "Fixed", "ruler": "Venus", "keywords": "steady, sensual, loyal", "gift": "building comfort that actually lasts \u2014 money, home, and trust included", "shadow": "stubbornness that mistakes every change for a loss"}, {"slug": "gemini", "name": "Gemini", "glyph": "\u264a", "dates": "May 21 \u2013 Jun 20", "element": "Air", "mode": "Mutable", "ruler": "Mercury", "keywords": "curious, quick, versatile", "gift": "connecting ideas and people that nobody else thought to introduce", "shadow": "scattered attention that leaves conversations \u2014 and partners \u2014 half-finished"}, {"slug": "cancer", "name": "Cancer", "glyph": "\u264b", "dates": "Jun 21 \u2013 Jul 22", "element": "Water", "mode": "Cardinal", "ruler": "the Moon", "keywords": "intuitive, protective, devoted", "gift": "making people feel genuinely at home, wherever that home happens to be", "shadow": "retreating into the shell and expecting others to guess why"}, {"slug": "leo", "name": "Leo", "glyph": "\u264c", "dates": "Jul 23 \u2013 Aug 22", "element": "Fire", "mode": "Fixed", "ruler": "the Sun", "keywords": "radiant, generous, proud", "gift": "making ordinary moments feel like occasions worth dressing up for", "shadow": "pride that hears every critique as a demotion"}, {"slug": "virgo", "name": "Virgo", "glyph": "\u264d", "dates": "Aug 23 \u2013 Sep 22", "element": "Earth", "mode": "Mutable", "ruler": "Mercury", "keywords": "precise, helpful, discerning", "gift": "quietly fixing the system everyone else had learned to live with", "shadow": "criticism \u2014 of self first, then of everyone within range"}, {"slug": "libra", "name": "Libra", "glyph": "\u264e", "dates": "Sep 23 \u2013 Oct 22", "element": "Air", "mode": "Cardinal", "ruler": "Venus", "keywords": "graceful, fair, partnership-minded", "gift": "turning conflict into conversation and rooms into places people want to stay", "shadow": "indecision that outsources every hard choice to whoever is nearest"}, {"slug": "scorpio", "name": "Scorpio", "glyph": "\u264f", "dates": "Oct 23 \u2013 Nov 21", "element": "Water", "mode": "Fixed", "ruler": "Pluto", "keywords": "intense, private, transformative", "gift": "seeing exactly what is going on beneath the polite surface", "shadow": "control and suspicion that test people until they fail"}, {"slug": "sagittarius", "name": "Sagittarius", "glyph": "\u2650", "dates": "Nov 22 \u2013 Dec 21", "element": "Fire", "mode": "Mutable", "ruler": "Jupiter", "keywords": "honest, adventurous, philosophical", "gift": "turning setbacks into stories and strangers into travel companions", "shadow": "restlessness and bluntness that trample feelings on the way to the truth"}, {"slug": "capricorn", "name": "Capricorn", "glyph": "\u2651", "dates": "Dec 22 \u2013 Jan 19", "element": "Earth", "mode": "Cardinal", "ruler": "Saturn", "keywords": "ambitious, disciplined, dry-witted", "gift": "climbing steadily while everyone else is still announcing the climb", "shadow": "workaholism and emotional armour that partners have to excavate"}, {"slug": "aquarius", "name": "Aquarius", "glyph": "\u2652", "dates": "Jan 20 \u2013 Feb 18", "element": "Air", "mode": "Fixed", "ruler": "Uranus", "keywords": "original, humane, independent", "gift": "imagining the future early and inviting everyone else into it", "shadow": "detachment that treats feelings as an interesting weather report"}, {"slug": "pisces", "name": "Pisces", "glyph": "\u2653", "dates": "Feb 19 \u2013 Mar 20", "element": "Water", "mode": "Mutable", "ruler": "Neptune", "keywords": "compassionate, artistic, dreamy", "gift": "feeling what a room needs before anyone says it out loud", "shadow": "escapism and boundaries so soft they dissolve under pressure"}];
var I18N=window.RZT_I18N||null;
if(I18N&&I18N.signs)SIGNS.forEach(function(s,i){if(I18N.signs[i])s.name=I18N.signs[i];});
var bySlug={}; SIGNS.forEach(function(s,i){s.i=i;bySlug[s.slug]=s;});
function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
window.RZT={SIGNS:SIGNS,bySlug:bySlug,esc:esc};

/* ---- starfield (paused when hidden / reduced motion) ---- */
(function(){
  var c=document.getElementById("stars"); if(!c) return;
  var ctx=c.getContext("2d"),stars=[],W=0,H=0,raf=null;
  var reduced=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function resize(){W=c.width=window.innerWidth;H=c.height=window.innerHeight;
    stars=[];var n=Math.min(220,Math.floor(W*H/9000));
    for(var i=0;i<n;i++)stars.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.4+.3,p:Math.random()*6.28,s:.4+Math.random()*.9,g:Math.random()<.18});}
  function draw(t){ctx.clearRect(0,0,W,H);
    for(var i=0;i<stars.length;i++){var s=stars[i];var a=reduced?.8:(.45+.45*Math.sin(t/900*s.s+s.p));
      ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,6.29);
      ctx.fillStyle=s.g?"rgba(232,199,102,"+a+")":"rgba(220,228,255,"+a+")";ctx.fill();}
    if(!reduced&&!document.hidden)raf=requestAnimationFrame(draw);}
  resize();window.addEventListener("resize",resize);
  raf=requestAnimationFrame(draw);
  document.addEventListener("visibilitychange",function(){if(!document.hidden&&!reduced)raf=requestAnimationFrame(draw);});
})();

/* ---- compatibility scoring (mirror of score.py) ---- */
var EL={"Fire":92,"Earth":90,"Air":88,"Water":91,"Air|Fire":88,"Earth|Water":90,"Earth|Fire":58,"Fire|Water":52,"Air|Earth":60,"Air|Water":64};
var MD={"Cardinal":55,"Fixed":50,"Mutable":78,"Cardinal|Fixed":62,"Cardinal|Mutable":74,"Fixed|Mutable":70};
var ANG={0:70,1:62,2:88,3:48,4:95,5:58,6:66};
var RULER_EL={"Mars":"Fire","Venus":"Earth","Mercury":"Air","the Moon":"Water","the Sun":"Fire","Pluto":"Water","Jupiter":"Fire","Saturn":"Earth","Uranus":"Air","Neptune":"Water"};
var RULER_BONUS={"Mars|Venus":92,"the Moon|the Sun":90,"Jupiter|Mercury":80,"the Moon|Venus":86,"Mars|Pluto":78,"Mercury|Saturn":72,"Jupiter|Neptune":84,"Neptune|Venus":88,"Jupiter|the Sun":88,"Pluto|Saturn":60,"Mars|Saturn":55,"Mercury|Neptune":62};
function pairKey(x,y){return x===y?x:[x,y].sort().join("|");}
function clamp(x){return Math.max(35,Math.min(98,Math.round(x)));}
function scorePair(aSlug,bSlug){
  var a=bySlug[aSlug],b=bySlug[bSlug];
  var element=EL[pairKey(a.element,b.element)],mode=MD[pairKey(a.mode,b.mode)];
  var ruler=a.ruler===b.ruler?85:(RULER_BONUS[pairKey(a.ruler,b.ruler)]!=null?RULER_BONUS[pairKey(a.ruler,b.ruler)]:EL[pairKey(RULER_EL[a.ruler],RULER_EL[b.ruler])]-6);
  var yang=function(e){return e==="Fire"||e==="Air";};
  var polarity=yang(a.element)===yang(b.element)?72:84;
  var d=Math.min(Math.abs(a.i-b.i),12-Math.abs(a.i-b.i)),angle=ANG[d];
  return{total:clamp(element*.40+mode*.20+ruler*.20+polarity*.10+angle*.10),
    love:clamp(element*.45+polarity*.20+angle*.20+ruler*.15),
    communication:clamp(mode*.35+ruler*.35+element*.30),
    trust:clamp(mode*.30+element*.30+ruler*.25+polarity*.15),
    long_term:clamp(element*.35+mode*.25+ruler*.20+angle*.20)};
}
window.RZT.scorePair=scorePair;
function verdict(t){if(I18N&&I18N.verdicts)return I18N.verdicts[t>=85?0:t>=75?1:t>=65?2:t>=55?3:4];
return t>=85?"A rare, naturally harmonious match":t>=75?"A strong match with real staying power":t>=65?"A workable match that rewards effort":t>=55?"A challenging match with genuine growth in it":"A difficult match — chemistry must do heavy lifting";}
function pairSlug(a,b){return bySlug[a].i<=bySlug[b].i?a+"-"+b:b+"-"+a;}
window.RZT.pairSlug=pairSlug;

function bar(label,v){return '<div class="bar-row"><span>'+label+'</span><span class="bar"><i style="width:'+v+'%"></i></span><b>'+v+'</b></div>';}
function compatResultHTML(aSlug,bSlug){
  var a=bySlug[aSlug],b=bySlug[bSlug],s=scorePair(aSlug,bSlug);
  var el=function(e){return I18N&&I18N.elements&&I18N.elements[e]?I18N.elements[e]:e;};
  var brief=I18N? (a.glyph+" "+a.name+" ("+el(a.element)+") + "+b.glyph+" "+b.name+" ("+el(b.element)+") — "+verdict(s.total)+".")
    : a.name+" ("+a.element+", "+a.keywords+") meets "+b.name+" ("+b.element+", "+b.keywords+"). "+
    a.name+" brings "+a.gift+"; "+b.name+" brings "+b.gift+". Watch "+a.name+"'s "+a.shadow+
    (aSlug===bSlug?" — doubled, because you share it.":" and "+b.name+"'s "+b.shadow+".");
  var B=I18N&&I18N.bars?I18N.bars:{love:"Love",communication:"Communication",trust:"Trust",long_term:"Long-term"};
  return '<div class="score-ring"><b>'+s.total+'</b><span>/ 100 '+(I18N&&I18N.match_word?esc(I18N.match_word):"match")+'</span></div>'+
   '<p style="text-align:center" class="serif"><strong style="font-size:24px">'+a.glyph+" "+a.name+" + "+b.glyph+" "+b.name+"</strong><br>"+verdict(s.total)+"</p>"+
   bar(B.love,s.love)+bar(B.communication,s.communication)+bar(B.trust,s.trust)+bar(B.long_term,s.long_term)+
   "<p>"+esc(brief)+"</p>"+
   '<p><a class="btn ghost" href="/compatibility/'+pairSlug(aSlug,bSlug)+'/">'+(I18N&&I18N.guide_link_text?esc(I18N.guide_link_text):"Read the full "+a.name+" and "+b.name+" compatibility guide")+'</a> '+
   '<button class="btn" data-deep-compat="'+aSlug+"|"+bSlug+'">'+(I18N&&I18N.deep_btn?esc(I18N.deep_btn):"Deep reading (Pro / Report)")+'</button></p>'+
   '<div class="deep-out"></div>'+
   '<p class="small">'+(I18N&&I18N.free_note?esc(I18N.free_note):"Free score from our element model: element 40% · mode 20% · rulers 20% · polarity 10% · sign angle 10%. Same pair, same score, every time. For entertainment.")+'</p>';
}
window.RZT.compatResultHTML=compatResultHTML;

document.querySelectorAll("[data-compat]").forEach(function(box){
  var selA=box.querySelector("[data-sign-a]"),selB=box.querySelector("[data-sign-b]"),
      btn=box.querySelector("[data-compat-go]"),out=box.querySelector("[data-compat-out]");
  if(!selA||!selB||!out)return;
  [selA,selB].forEach(function(sel){
    sel.innerHTML=SIGNS.map(function(s){return '<option value="'+s.slug+'">'+s.glyph+" "+s.name+" ("+s.dates+")</option>";}).join("");
  });
  selA.value=box.getAttribute("data-a")||"leo"; selB.value=box.getAttribute("data-b")||"aries";
  function run(){
    out.innerHTML=compatResultHTML(selA.value,selB.value);
    try{localStorage.setItem("rzt_compat",JSON.stringify({a:selA.value,b:selB.value,score:scorePair(selA.value,selB.value)}));}catch(e){}
    bindDeep(out);
  }
  if(btn)btn.addEventListener("click",run);
  selA.addEventListener("change",run); selB.addEventListener("change",run);
  run();
});

/* ---- deep reading (server-enforced Pro quota) ---- */
function bindDeep(root){
  (root||document).querySelectorAll("[data-deep-compat]").forEach(function(btn){
    if(btn._bound)return; btn._bound=true;
    btn.addEventListener("click",function(){
      var parts=btn.getAttribute("data-deep-compat").split("|");
      var out=btn.closest(".result, .tool, main").querySelector(".deep-out")||btn.parentNode;
      btn.disabled=true; btn.textContent="Unlocking…";
      fetch("/api/usage/consume",{method:"POST",headers:{"content-type":"application/json"},
        body:JSON.stringify({type:"compat",a:parts[0],b:parts[1]})})
      .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
      .then(function(res){
        btn.disabled=false; btn.textContent="Deep reading (Pro / Report)";
        if(res.ok&&res.j.html){out.innerHTML='<div class="card">'+res.j.html+'</div>';return;}
        if(res.j.error==="auth_required"){out.innerHTML='<div class="notice">Deep readings are a Pro feature. <a href="/api/auth/google/start?returnTo='+encodeURIComponent(location.pathname)+'">Sign in with Google</a>, then choose Pro Monthly $9.99, Pro Yearly $39, or the one-time Full Report $6.99 on the <a href="/pricing/">pricing page</a>.</div>';return;}
        if(res.j.error==="pro_required"||res.j.error==="quota_exceeded"){
          out.innerHTML='<div class="notice">'+(res.j.error==="quota_exceeded"?"You have used this month's deep-reading allowance. ":"")+
          'Unlock deep readings with <a href="/pricing/">Pro Monthly $9.99/month, Pro Yearly $39/year, or the one-time Full Report $6.99</a>.</div>';return;}
        out.innerHTML='<div class="notice">Deep reading could not be loaded just now — please try again in a moment. The free score above is fully yours. Questions: <a href="mailto:hello@realzodiactest.com">hello@realzodiactest.com</a></div>';
      }).catch(function(){btn.disabled=false;btn.textContent="Deep reading (Pro / Report)";
        out.innerHTML='<div class="notice err">Network error — please try again.</div>';});
    });
  });
}
window.RZT.bindDeep=bindDeep; bindDeep(document);

/* ---- account slot + checkout ---- */
var meCache=null;
window.RZT.me=function(){
  if(meCache)return meCache;
  meCache=fetch("/api/auth/me").then(function(r){return r.ok?r.json():null;}).catch(function(){return null;});
  return meCache;
};
(function(){
  var slot=document.getElementById("accountSlot"); if(!slot)return;
  window.RZT.me().then(function(me){
    if(me&&me.signedIn){
      var tier=me.tier||"free";
      slot.innerHTML=(me.picture?'<img src="'+esc(me.picture)+'" alt="">':"")+
        '<a href="/account/" style="color:var(--ink);text-decoration:none">'+esc(me.name||me.email)+'</a>'+
        '<span class="planpill'+(tier==="free"?" free":"")+'">'+(tier==="free"?"Free":tier==="yearly"?"Pro Yearly":"Pro Monthly")+"</span>";
    }else{
      slot.innerHTML='<a class="btn ghost" style="padding:8px 16px;min-height:40px" href="/api/auth/google/start?returnTo='+encodeURIComponent(location.pathname)+'">' + (I18N&&I18N.login?esc(I18N.login):"Login") + '</a>';
    }
  });
})();

function reportSnapshot(){
  var snap={created_at:new Date().toISOString()};
  try{
    var c=JSON.parse(localStorage.getItem("rzt_compat")||"null"); if(c)snap.compat=c;
    var ch=JSON.parse(localStorage.getItem("rzt_chart")||"null"); if(ch)snap.chart=ch;
    var ci=JSON.parse(localStorage.getItem("rzt_city")||"null");
    if(ci&&ci.result_id)snap.city={sign:ci.sign,result_id:ci.result_id,free:ci.free||null};
    else if(ci&&ci.top)localStorage.removeItem("rzt_city"); /* legacy Top5 purge */
  }catch(e){}
  return snap;
}
window.RZT.reportSnapshot=reportSnapshot;

document.querySelectorAll("[data-plan]").forEach(function(btn){
  btn.addEventListener("click",function(){
    var plan=btn.getAttribute("data-plan");
    if(plan==="free"){location.href="/zodiac-compatibility/";return;}
    var orig=btn.textContent; btn.disabled=true; btn.textContent="Opening checkout…";
    var body={plan:plan};
    if(plan==="report")body.report=reportSnapshot();
    fetch("/api/waffo/checkout",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(body)})
    .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
    .then(function(res){
      if(res.ok&&res.j.checkout_url){location.href=res.j.checkout_url;return;}
      btn.disabled=false; btn.textContent=orig;
      var msg=document.querySelector("[data-checkout-msg]");
      var text=res.j.error==="auth_required"
        ? 'Please <a href="/api/auth/google/start?returnTo=/pricing/">sign in with Google</a> first — your plan is attached to your account.'
        : res.j.error==="test_mode_owner_only"
        ? "Checkout could not be opened just now — please try again in a moment. Free tools are fully open meanwhile."
        : "Checkout could not be opened just now — please try again in a moment. Free tools are fully open meanwhile. Questions: hello@realzodiactest.com";
      if(msg){msg.innerHTML='<div class="notice">'+text+"</div>";msg.scrollIntoView({behavior:"smooth",block:"center"});}
      else alert("Checkout could not be opened just now — please try again in a moment.");
    }).catch(function(){btn.disabled=false;btn.textContent=orig;alert("Network error — please try again.");});
  });
});
})();
