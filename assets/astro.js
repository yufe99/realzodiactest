/* RealZodiacTest chart tools. Real ephemeris in the browser via
   Astronomy Engine (MIT, self-hosted). Birth data never leaves the
   device unless the user saves a chart to their account. */
(function(){
"use strict";
var R=window.RZT,SIGNS=R.SIGNS,esc=R.esc;
var PLANETS=["Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn","Uranus","Neptune","Pluto"];
var PGLYPH={Sun:"☉",Moon:"☽",Mercury:"☿",Venus:"♀",Mars:"♂",Jupiter:"♃",Saturn:"♄",Uranus:"♅",Neptune:"♆",Pluto:"♇"};
function norm(x){return ((x%360)+360)%360;}
function signOf(lon){return SIGNS[Math.floor(norm(lon)/30)];}
function degIn(lon){var d=norm(lon)%30;var dd=Math.floor(d),mm=Math.floor((d-dd)*60);return dd+"°"+(mm<10?"0":"")+mm+"′";}
function placements(date){
  var out={};
  out.Sun=Astronomy.SunPosition(date).elon;
  out.Moon=Astronomy.EclipticGeoMoon(date).lon;
  ["Mercury","Venus","Mars","Jupiter","Saturn","Uranus","Neptune","Pluto"].forEach(function(b){
    out[b]=Astronomy.Ecliptic(Astronomy.GeoVector(b,date,true)).elon;
  });
  return out;
}
function ascMc(date,lat,lon){
  var gast=Astronomy.SiderealTime(date); /* hours */
  var ramc=norm(gast*15+lon),r=ramc*Math.PI/180,e=23.4393*Math.PI/180,p=lat*Math.PI/180;
  var asc=norm(Math.atan2(Math.cos(r),-(Math.sin(r)*Math.cos(e)+Math.tan(p)*Math.sin(e)))*180/Math.PI);
  var mc=norm(Math.atan2(Math.tan(r),Math.cos(e))*180/Math.PI);
  if(Math.abs(((mc-ramc+540)%360)-180)>90)mc=norm(mc+180);
  return{asc:asc,mc:mc,ramc:ramc};
}
/* Local wall time in an IANA zone -> UTC Date, via Intl offset iteration
   (handles historical DST rules as the browser knows them). */
function tzOffsetMs(date,tz){
  var parts=new Intl.DateTimeFormat("en-US",{timeZone:tz,hour12:false,year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",second:"2-digit"}).formatToParts(date);
  var m={};parts.forEach(function(p){m[p.type]=p.value;});
  var asUTC=Date.UTC(+m.year,+m.month-1,+m.day,+m.hour%24,+m.minute,+m.second);
  return asUTC-date.getTime();
}
function zonedToUtc(y,mo,d,hh,mm,tz){
  var guess=Date.UTC(y,mo-1,d,hh,mm);
  for(var i=0;i<3;i++){guess=Date.UTC(y,mo-1,d,hh,mm)-tzOffsetMs(new Date(guess),tz);}
  return new Date(guess);
}
window.RZT.astro={placements:placements,ascMc:ascMc,zonedToUtc:zonedToUtc,signOf:signOf,degIn:degIn,norm:norm};

var ROLE_BRIEF={
 Sun:{Fire:"Your core identity runs on enthusiasm and visibility — you recharge by doing, leading, and being seen trying.",
      Earth:"Your core identity is built on steadiness and results — you recharge through comfort, craft, and things that last.",
      Air:"Your core identity is mental and social — you recharge through ideas, conversation, and interesting people.",
      Water:"Your core identity is feeling-led and intuitive — you recharge through closeness, imagination, and emotional honesty."},
 Moon:{Fire:"Emotionally you need movement and honesty; feelings that cannot be expressed turn into restlessness fast.",
       Earth:"Emotionally you need security and sensory comfort; a stable home and predictable affection calm your whole system.",
       Air:"Emotionally you need to talk it out; naming a feeling is how you digest it, and boredom feels like rejection.",
       Water:"Emotionally you absorb the room; you need gentleness, privacy, and people who do not mock the sensitive parts."},
 Rising:{Fire:"You come across warm, direct, and ready — people meet your energy before they meet your caution.",
         Earth:"You come across calm, capable, and grounded — people trust you with practical things on sight.",
         Air:"You come across curious and sociable — people meet your mind and your humour first.",
         Water:"You come across gentle and intuitive — people confide in you quickly, sometimes before you have agreed to it."}
};
function big3Card(role,lon){
  var s=signOf(lon);
  return '<div class="card"><div class="small" style="letter-spacing:.1em;text-transform:uppercase">'+role+'</div>'+
   '<div class="glyph">'+s.glyph+'</div><div class="serif" style="font-size:28px">'+s.name+'</div>'+
   '<div class="deg">'+degIn(lon)+" "+s.name+'</div><p class="small">'+esc(ROLE_BRIEF[role][s.element])+" "+esc(s.name)+" is "+esc(s.keywords)+"; its gift is "+esc(s.gift)+".</p></div>";
}
function wheelSVG(pl,asc){
  var cx=190,cy=190,R1=178,R2=132;
  var base=asc!=null?asc:0; /* ASC at left (180deg screen) */
  function pt(lon,r){var a=(180-(norm(lon)-base))*Math.PI/180;return[cx+r*Math.cos(a),cy-r*Math.sin(a)];}
  var out='<svg viewBox="0 0 380 380" width="100%" style="max-width:420px" role="img" aria-label="Birth chart wheel">';
  out+='<circle cx="'+cx+'" cy="'+cy+'" r="'+R1+'" fill="rgba(10,16,36,.6)" stroke="rgba(212,175,55,.5)"/>';
  out+='<circle cx="'+cx+'" cy="'+cy+'" r="'+R2+'" fill="none" stroke="rgba(212,175,55,.35)"/>';
  out+='<circle cx="'+cx+'" cy="'+cy+'" r="62" fill="none" stroke="rgba(212,175,55,.25)"/>';
  for(var i=0;i<12;i++){
    var lon=i*30,p1=pt(lon,R2),p2=pt(lon,R1),mid=pt(lon+15,(R1+R2)/2);
    out+='<line x1="'+p1[0].toFixed(1)+'" y1="'+p1[1].toFixed(1)+'" x2="'+p2[0].toFixed(1)+'" y2="'+p2[1].toFixed(1)+'" stroke="rgba(212,175,55,.35)"/>';
    out+='<text x="'+mid[0].toFixed(1)+'" y="'+(mid[1]+7).toFixed(1)+'" text-anchor="middle" font-size="21" fill="#E8C766">'+SIGNS[i].glyph+"</text>";
  }
  PLANETS.forEach(function(b){
    if(pl[b]==null)return;
    var p=pt(pl[b],104),q=pt(pl[b],R2);
    out+='<line x1="'+q[0].toFixed(1)+'" y1="'+q[1].toFixed(1)+'" x2="'+p[0].toFixed(1)+'" y2="'+p[1].toFixed(1)+'" stroke="rgba(232,199,102,.45)"/>';
    out+='<text x="'+p[0].toFixed(1)+'" y="'+(p[1]+6).toFixed(1)+'" text-anchor="middle" font-size="17" fill="#EDE6D6">'+PGLYPH[b]+"</text>";
  });
  if(asc!=null){
    var a1=pt(asc,R1+4);
    out+='<text x="8" y="'+(cy-8)+'" font-size="13" fill="#E8C766">ASC</text>';
    out+='<line x1="'+(cx-R1-4)+'" y1="'+cy+'" x2="'+(cx-62)+'" y2="'+cy+'" stroke="#D4AF37" stroke-width="1.6"/>';
  }
  out+='<text x="'+cx+'" y="'+(cy+5)+'" text-anchor="middle" font-size="20" fill="#E8C766">✦</text></svg>';
  return out;
}
function aspects(pl){
  var defs=[[0,"Conjunction ☌",8],[60,"Sextile ⚹",4],[90,"Square □",6],[120,"Trine △",6],[180,"Opposition ☍",8]];
  var rows=[];
  for(var i=0;i<PLANETS.length;i++)for(var j=i+1;j<PLANETS.length;j++){
    var d=Math.abs(norm(pl[PLANETS[i]]-pl[PLANETS[j]]));if(d>180)d=360-d;
    for(var k=0;k<defs.length;k++){
      if(Math.abs(d-defs[k][0])<=defs[k][2]){
        rows.push("<tr><td>"+PGLYPH[PLANETS[i]]+" "+PLANETS[i]+"</td><td>"+defs[k][1]+"</td><td>"+PGLYPH[PLANETS[j]]+" "+PLANETS[j]+"</td><td>orb "+Math.abs(d-defs[k][0]).toFixed(1)+"°</td></tr>");
        break;
      }
    }
  }
  return rows.length?'<table><tr><th>Planet</th><th>Aspect</th><th>Planet</th><th>Orb</th></tr>'+rows.join("")+"</table>":
    '<p class="small">No major aspects within orb (conjunction 8°, sextile 4°, square 6°, trine 6°, opposition 8°).</p>';
}

/* ---- birthplace autocomplete ---- */
var citiesPromise=null;
function loadCities(){
  if(!citiesPromise)citiesPromise=fetch("/assets/cities.json").then(function(r){return r.json();});
  return citiesPromise;
}
document.querySelectorAll("[data-city-input]").forEach(function(input){
  var box=input.parentNode,menu=document.createElement("div");
  menu.style.cssText="position:relative";
  var list=document.createElement("div");
  list.style.cssText="position:absolute;left:0;right:0;top:2px;z-index:30;background:#0d1531;border:1px solid rgba(212,175,55,.4);border-radius:10px;max-height:260px;overflow:auto;display:none";
  box.appendChild(menu);menu.appendChild(list);
  input.addEventListener("focus",loadCities);
  input.addEventListener("input",function(){
    input.removeAttribute("data-lat");input.removeAttribute("data-lon");input.removeAttribute("data-tz");
    var q=input.value.trim().toLowerCase(); if(q.length<2){list.style.display="none";return;}
    loadCities().then(function(cities){
      var hits=[];
      for(var i=0;i<cities.length&&hits.length<9;i++){
        if(cities[i][0].toLowerCase().indexOf(q)===0)hits.push(cities[i]);
      }
      if(hits.length<9)for(var j=0;j<cities.length&&hits.length<9;j++){
        if(cities[j][0].toLowerCase().indexOf(q)>0&&hits.indexOf(cities[j])<0)hits.push(cities[j]);
      }
      list.innerHTML=hits.map(function(c,idx){
        return '<button type="button" data-idx="'+idx+'" style="display:block;width:100%;text-align:left;background:none;border:0;color:#EDE6D6;padding:10px 12px;cursor:pointer;font-size:15px">'+
          esc(c[0])+(c[1]?", "+esc(c[1]):"")+", "+esc(c[2])+' <span style="color:#A79F8D">'+esc(c[5])+"</span></button>";
      }).join("")||'<div style="padding:10px 12px;color:#A79F8D">No match — use the manual coordinates option below.</div>';
      list.style.display="block";
      list.querySelectorAll("button").forEach(function(b){
        b.addEventListener("click",function(){
          var c=hits[+b.getAttribute("data-idx")];
          input.value=c[0]+(c[1]?", "+c[1]:"")+", "+c[2];
          input.setAttribute("data-lat",c[3]);input.setAttribute("data-lon",c[4]);input.setAttribute("data-tz",c[5]);
          list.style.display="none";
        });
      });
    });
  });
  document.addEventListener("click",function(e){if(!box.contains(e.target))list.style.display="none";});
});

/* ---- chart forms ---- */
document.querySelectorAll("[data-chart-form]").forEach(function(form){
  var kind=form.getAttribute("data-chart-form");
  var out=form.parentNode.querySelector("[data-chart-out]");
  var manualToggle=form.querySelector("[data-manual-toggle]");
  var manual=form.querySelector("[data-manual]");
  if(manualToggle&&manual)manualToggle.addEventListener("click",function(e){e.preventDefault();manual.hidden=!manual.hidden;});
  form.addEventListener("submit",function(e){
    e.preventDefault();
    try{compute();}catch(err){out.innerHTML='<div class="notice err">'+esc(err.message||err)+"</div>";}
  });
  function val(sel){var el=form.querySelector(sel);return el?el.value.trim():"";}
  function compute(){
    var dateStr=val("[data-birth-date]"),timeStr=val("[data-birth-time]");
    if(!dateStr)throw new Error("Please enter your birth date.");
    var dp=dateStr.split("-").map(Number);
    var cityInput=form.querySelector("[data-city-input]");
    var lat=null,lon=null,tz=null,place="";
    if(manual&&!manual.hidden){
      lat=parseFloat(val("[data-lat]"));lon=parseFloat(val("[data-lon]"));tz=val("[data-tz]");
      if(isNaN(lat)||isNaN(lon)||!tz)throw new Error("Manual option needs latitude, longitude, and a time zone.");
      place="manual coordinates";
    }else if(cityInput&&cityInput.getAttribute("data-lat")){
      lat=parseFloat(cityInput.getAttribute("data-lat"));lon=parseFloat(cityInput.getAttribute("data-lon"));
      tz=cityInput.getAttribute("data-tz");place=cityInput.value;
    }
    var hasTime=!!timeStr;
    var hh=12,mm=0;
    if(hasTime){var tp=timeStr.split(":").map(Number);hh=tp[0];mm=tp[1]||0;}
    var utc;
    if(tz)utc=zonedToUtc(dp[0],dp[1],dp[2],hh,mm,tz);
    else utc=new Date(Date.UTC(dp[0],dp[1]-1,dp[2],hh,mm));
    if(kind==="sign"||kind==="real"){renderSign(dp,utc,kind);return;}
    var pl=placements(utc);
    var angles=(hasTime&&lat!=null)?ascMc(utc,lat,lon):null;
    renderChart(pl,angles,{date:dateStr,time:timeStr||null,place:place,tz:tz,utc:utc.toISOString(),hasTime:hasTime,hasPlace:lat!=null});
  }
  function renderSign(dp,utc,kind){
    var lon=Astronomy.SunPosition(utc).elon,s=signOf(lon);
    var into=norm(lon)%30,toNext=30-into;
    var cuspNote="";
    if(into<1.2||toNext<1.2){
      var target=into<1.2?norm(Math.floor(norm(lon)/30)*30):norm((Math.floor(norm(lon)/30)+1)*30);
      var when=Astronomy.SearchSunLongitude(target,new Date(utc.getTime()-3*864e5),6);
      cuspNote='<p><strong>Cusp birth:</strong> the Sun entered '+s.name+" at "+degIn(lon)+
        (when?" — the exact ingress was "+when.date.toUTCString()+".":"")+
        " Fixed date tables guess here; the real Sun longitude does not. Your birth time and time zone decide the sign, which is why this calculator asks for them.</p>";
    }
    var sidereal=signOf(lon-24.1);
    var html='<div class="big3" style="grid-template-columns:1fr;max-width:420px;margin:18px auto">'+big3Card("Sun",lon)+"</div>"+
      "<p>Your Sun was at <strong>"+degIn(lon)+" "+s.name+"</strong> — "+s.name+" ("+s.dates+") is "+s.element+", "+s.mode+", ruled by "+s.ruler+", and known for being "+s.keywords+". Its gift is "+s.gift+"; its shadow is "+s.shadow+".</p>"+cuspNote;
    if(kind==="real"){
      html+="<p><strong>About the “real” sign:</strong> Western astrology uses the tropical zodiac, anchored to the seasons (0° Aries = the March equinox), so your sign above is the one Western charts use. The sidereal zodiac, used in Vedic astrology, is anchored to the fixed stars and has drifted about 24° since antiquity — by that reckoning your Sun falls in <strong>"+sidereal.name+"</strong>. Ophiuchus is a real constellation the Sun passes through, but it was never one of the twelve 30° signs of either zodiac, so it does not change your sign in any living tradition. Neither system is “fake”; they are different coordinate choices, and this site uses the tropical one throughout.</p>";
    }
    html+='<p><a class="btn" href="/big-three-calculator/">Now find your Moon and Rising signs</a></p>'+
      '<p class="small">Computed from the Sun\'s true ecliptic longitude (Astronomy Engine, MIT) in your browser. For entertainment.</p>';
    out.innerHTML=html;
    try{localStorage.setItem("rzt_chart",JSON.stringify({sun:s.slug,sun_lon:lon}));}catch(e){}
  }
  function renderChart(pl,angles,meta){
    var sun=signOf(pl.Sun),moon=signOf(pl.Moon);
    var html="";
    if(kind==="rising"){
      if(!angles){out.innerHTML='<div class="notice">Your Rising sign (Ascendant) needs an exact birth <strong>time</strong> and <strong>place</strong> — it changes roughly every two hours, so we will not guess it. Add both above and calculate again. Meanwhile your Sun is in '+sun.name+" and your Moon in "+moon.name+'.</div>';return;}
      html+='<div class="big3" style="grid-template-columns:1fr;max-width:420px;margin:18px auto">'+big3Card("Rising",angles.asc)+"</div>"+
        "<p>Your Ascendant is <strong>"+degIn(angles.asc)+" "+signOf(angles.asc).name+"</strong>, with the Midheaven at "+degIn(angles.mc)+" "+signOf(angles.mc).name+". The Rising sign is the zodiac sign that was climbing over the eastern horizon at your birth minute — it sets your chart ruler and the whole-sign houses, and it is the first thing people sense about you.</p>";
    }else if(kind==="moon"){
      html+='<div class="big3" style="grid-template-columns:1fr;max-width:420px;margin:18px auto">'+big3Card("Moon",pl.Moon)+"</div>"+
        "<p>Your Moon was at <strong>"+degIn(pl.Moon)+" "+moon.name+"</strong>. The Moon changes sign roughly every 2.5 days, so birth time matters"+(meta.hasTime?" — and yours is included.":" — without a birth time this uses midday, and if you were born near a sign change the Moon could sit in the neighbouring sign. Add your birth time for certainty.")+"</p>";
    }else if(kind==="sunmoonrising"){
      html+='<div class="big3">'+big3Card("Sun",pl.Sun)+big3Card("Moon",pl.Moon)+
        (angles?big3Card("Rising",angles.asc):
          '<div class="card"><div class="small" style="letter-spacing:.1em;text-transform:uppercase">Rising</div><div class="glyph">?</div><p class="small">Needs your birth <strong>time</strong> and <strong>place</strong> — the Ascendant changes about every two hours, so we never guess it. Add both above to complete the trio.</p></div>')+"</div>";
      var trio=[sun,moon]; if(angles)trio.push(signOf(angles.asc));
      var counts={Fire:0,Earth:0,Air:0,Water:0};
      trio.forEach(function(x){counts[x.element]++;});
      var missing=Object.keys(counts).filter(function(e){return counts[e]===0;});
      var missNote={Fire:"no Fire in the trio — spark and appetite have to be borrowed from other people or built deliberately",
        Earth:"no Earth in the trio — practical follow-through is a learned skill, not a default",
        Air:"no Air in the trio — feelings and instincts lead, and talking things through takes effort",
        Water:"no Water in the trio — emotions get processed as problems to solve before they get felt"};
      html+="<p><strong>In one line:</strong> a "+sun.name+" Sun (what you are becoming), a "+moon.name+" Moon (what you need to feel okay)"+
        (angles?", and "+signOf(angles.asc).name+" Rising (how people meet you)":"")+". ";
      var top=Object.keys(counts).sort(function(a,b){return counts[b]-counts[a];})[0];
      if(counts[top]===3)html+="All three in "+top+" — one weather system, vivid and consistent, and genuinely puzzled by people who need what you never need. ";
      else if(counts[top]===2)html+=top+" runs the trio ("+counts[top]+" of 3), so that element sets the default mood the third sign has to negotiate with. ";
      else html+="Three different elements in one trio — no single default mode, which usually reads as versatile to others and slightly contradictory to yourself. ";
      if(angles&&missing.length)html+="Note the gap: "+missing.map(function(e){return missNote[e];}).join("; ")+".";
      html+="</p>";
      if(!meta.hasTime){
        var into=norm(pl.Moon)%30,edge=Math.min(into,30-into);
        html+='<p class="small">No birth time entered, so the Moon above is computed for midday. '+
          (edge<7?"<strong>Careful:</strong> your Moon sits only "+edge.toFixed(1)+"° from a sign boundary, and the Moon moves about 13° a day — born early or late in the day, it could sit in the neighbouring sign. A birth time settles it."
                 :"Your Moon is "+edge.toFixed(1)+"° from the nearest sign boundary, so the time of day almost certainly does not change its sign.")+"</p>";
      }
      html+='<p class="small">Want the chart wheel, planet placements, and aspects behind this trio? The <a href="/big-three-calculator/">Big Three calculator</a> and <a href="/birth-chart-calculator/">birth chart calculator</a> run the same calculation with the wide shot.</p>';
    }else{
      html+='<div class="big3">'+big3Card("Sun",pl.Sun)+big3Card("Moon",pl.Moon)+
        (angles?big3Card("Rising",angles.asc):
          '<div class="card"><div class="small" style="letter-spacing:.1em;text-transform:uppercase">Rising</div><div class="glyph">?</div><p class="small">Needs your birth <strong>time</strong> and <strong>place</strong> — the Ascendant changes about every two hours, so we never guess it. Add both above to complete your Big Three.</p></div>')+"</div>";
    }
    if(kind==="birth"||kind==="bigthree"){
      html+='<div class="wheel-wrap">'+wheelSVG(pl,angles?angles.asc:null)+"</div>";
      var rows=PLANETS.map(function(b){
        var s=signOf(pl[b]);
        var house=angles?((s.i-signOf(angles.asc).i+12)%12)+1:null;
        return "<tr><td>"+PGLYPH[b]+" "+b+"</td><td>"+s.glyph+" "+s.name+"</td><td>"+degIn(pl[b])+"</td><td>"+s.element+"</td>"+(angles?"<td>House "+house+"</td>":"")+"</tr>";
      }).join("");
      if(angles)rows+="<tr><td>ASC Ascendant</td><td>"+signOf(angles.asc).glyph+" "+signOf(angles.asc).name+"</td><td>"+degIn(angles.asc)+"</td><td>"+signOf(angles.asc).element+"</td><td>House 1</td></tr>"+
        "<tr><td>MC Midheaven</td><td>"+signOf(angles.mc).glyph+" "+signOf(angles.mc).name+"</td><td>"+degIn(angles.mc)+"</td><td>"+signOf(angles.mc).element+"</td><td>—</td></tr>";
      html+="<h3>Your placements</h3><table><tr><th>Body</th><th>Sign</th><th>Degree</th><th>Element</th>"+(angles?"<th>Whole-sign house</th>":"")+"</tr>"+rows+"</table>";
      html+="<h3>Major aspects</h3>"+aspects(pl);
    }
    html+='<p><button class="btn" data-deep-chart>Deep chart reading (Pro / Report)</button> '+
      '<button class="btn ghost" data-save-chart>Save chart to my account</button></p><div class="deep-out"></div>'+
      '<p class="small">Real ephemeris calculation in your browser (Astronomy Engine, MIT; whole-sign houses). '+
      (meta.tz?"Birth time converted from "+esc(meta.tz)+" to UTC, including historical daylight-saving rules. ":"")+
      "Your birth data stays on this device unless you save the chart. For entertainment.</p>";
    out.innerHTML=html;
    var snapshot={sun:sun.slug,moon:moon.slug,rising:angles?signOf(angles.asc).slug:null,
      placements:{},asc:angles?angles.asc:null,mc:angles?angles.mc:null,meta:meta};
    PLANETS.forEach(function(b){snapshot.placements[b]=pl[b];});
    try{localStorage.setItem("rzt_chart",JSON.stringify(snapshot));}catch(e){}
    var deepBtn=out.querySelector("[data-deep-chart]");
    if(deepBtn)deepBtn.addEventListener("click",function(){
      var dout=out.querySelector(".deep-out");deepBtn.disabled=true;deepBtn.textContent="Unlocking…";
      fetch("/api/usage/consume",{method:"POST",headers:{"content-type":"application/json"},
        body:JSON.stringify({type:"chart",placements:snapshot.placements,asc:snapshot.asc})})
      .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
      .then(function(res){
        deepBtn.disabled=false;deepBtn.textContent="Deep chart reading (Pro / Report)";
        if(res.ok&&res.j.html){dout.innerHTML='<div class="card">'+res.j.html+"</div>";return;}
        dout.innerHTML='<div class="notice">Deep chart readings are included in <a href="/pricing/">Pro Monthly $9.99/month (3 chart archives), Pro Yearly $39/year (10 archives), or the one-time Full Report $6.99</a>. '+
          (res.j.error==="auth_required"?'<a href="/api/auth/google/start?returnTo='+encodeURIComponent(location.pathname)+'">Sign in with Google</a> first.':"")+"</div>";
      }).catch(function(){deepBtn.disabled=false;dout.innerHTML='<div class="notice err">Network error — please try again.</div>';});
    });
    var saveBtn=out.querySelector("[data-save-chart]");
    if(saveBtn)saveBtn.addEventListener("click",function(){
      saveBtn.disabled=true;
      fetch("/api/charts",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({chart:snapshot})})
      .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
      .then(function(res){
        saveBtn.disabled=false;
        var dout=out.querySelector(".deep-out");
        if(res.ok){dout.innerHTML='<div class="notice ok">Saved. See it any time on your <a href="/account/">account page</a>.</div>';return;}
        dout.innerHTML='<div class="notice">'+(res.j.error==="auth_required"
          ?'<a href="/api/auth/google/start?returnTo='+encodeURIComponent(location.pathname)+'">Sign in with Google</a> to save charts to your account. Pro Monthly saves 3 chart archives, Pro Yearly 10.'
          :"Chart archives are a Pro feature: <a href=\"/pricing/\">Pro Monthly $9.99/month (3 archives) or Pro Yearly $39/year (10 archives)</a>.")+"</div>";
      }).catch(function(){saveBtn.disabled=false;});
    });
  }
});

/* ---- daily horoscope ---- */
document.querySelectorAll("[data-daily]").forEach(function(box){
  var sel=box.querySelector("[data-daily-sign]"),out=box.querySelector("[data-daily-out]");
  if(!sel||!out)return;
  sel.innerHTML=SIGNS.map(function(s){return '<option value="'+s.slug+'">'+s.glyph+" "+s.name+"</option>";}).join("");
  try{var saved=JSON.parse(localStorage.getItem("rzt_chart")||"null");if(saved&&saved.sun)sel.value=saved.sun;}catch(e){}
  function run(){
    var now=new Date(),pl=placements(now);
    var sunSign=signOf(pl.Sun),moonSign=signOf(pl.Moon),me=R.bySlug[sel.value];
    var phase=Astronomy.MoonPhase(now);
    var phaseName=phase<22.5||phase>=337.5?"New Moon":phase<67.5?"Waxing Crescent":phase<112.5?"First Quarter":phase<157.5?"Waxing Gibbous":phase<202.5?"Full Moon":phase<247.5?"Waning Gibbous":phase<292.5?"Last Quarter":"Waning Crescent";
    var rel=(me.i-sunSign.i+12)%12;
    var themes=["identity and fresh starts","money and resources","messages and short trips","home and family","pleasure, romance, and creativity","work, health, and routine","partnerships and agreements","shared resources and deep change","travel, study, and big questions","career and public life","friends, groups, and future plans","rest, dreams, and letting go"];
    var moonTone={Fire:"The Moon in "+moonSign.name+" adds spark and appetite — feelings want action today.",
      Earth:"The Moon in "+moonSign.name+" asks for comfort and proof — feelings settle through the senses today.",
      Air:"The Moon in "+moonSign.name+" wants conversation — feelings clear up once they are said out loud today.",
      Water:"The Moon in "+moonSign.name+" deepens intuition — feelings run close to the surface today."};
    var today=now.toLocaleDateString("en-US",{weekday:"long",year:"numeric",month:"long",day:"numeric"});
    out.innerHTML="<h3>"+me.glyph+" "+me.name+" — "+today+"</h3>"+
      "<p>The Sun is in "+sunSign.name+" ("+degIn(pl.Sun)+") and the Moon in "+moonSign.name+" ("+degIn(pl.Moon)+"), under a "+phaseName+". For "+me.name+", the Sun is lighting up your sector of <strong>"+themes[rel]+"</strong> — that is where today's energy concentrates.</p>"+
      "<p>"+moonTone[moonSign.element]+" Lean into what "+me.name+" does best: "+me.gift+". Keep an eye on the shadow side — "+me.shadow+" — especially before noon.</p>"+
      '<p><button class="btn" data-daily-pro>Personalised horoscope from my birth chart (Pro)</button></p><div class="deep-out"></div>'+
      '<p class="small">Free edition: your Sun sign against today\'s real Sun and Moon positions, computed in your browser. Pro reads today\'s transits against your own Big Three. For entertainment.</p>';
    var btn=out.querySelector("[data-daily-pro]");
    btn.addEventListener("click",function(){
      var saved=null;try{saved=JSON.parse(localStorage.getItem("rzt_chart")||"null");}catch(e){}
      var dout=out.querySelector(".deep-out");
      if(!saved||!saved.sun){dout.innerHTML='<div class="notice">First calculate your <a href="/big-three-calculator/">Big Three</a> so we know your Sun, Moon, and Rising signs, then come back — your chart is remembered on this device.</div>';return;}
      btn.disabled=true;
      fetch("/api/daily",{method:"POST",headers:{"content-type":"application/json"},
        body:JSON.stringify({sun:saved.sun,moon:saved.moon,rising:saved.rising,transitSun:sunSign.slug,transitMoon:moonSign.slug})})
      .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
      .then(function(res){
        btn.disabled=false;
        if(res.ok&&res.j.html){dout.innerHTML='<div class="card">'+res.j.html+"</div>";return;}
        dout.innerHTML='<div class="notice">Personalised daily horoscopes are a Pro feature: <a href="/pricing/">Pro Monthly $9.99/month or Pro Yearly $39/year</a>.'+
          (res.j.error==="auth_required"?' <a href="/api/auth/google/start?returnTo=/daily-horoscope/">Sign in with Google</a> first.':"")+"</div>";
      }).catch(function(){btn.disabled=false;dout.innerHTML='<div class="notice err">Network error — please try again.</div>';});
    });
  }
  sel.addEventListener("change",run);run();
});
})();
