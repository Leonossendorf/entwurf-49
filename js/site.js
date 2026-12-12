/* St. Petronilla Wettringen – Website von Leon Oßendorf */
(function(){
'use strict';
var $=function(s,c){return (c||document).querySelector(s)};
var $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
var html=document.documentElement;

/* Kopfhöhe messen (für Klappfelder und Sprungziele) */
var kopfEl=document.getElementById('kopf');
function kopfHoehe(){if(kopfEl)html.style.setProperty('--kopf',kopfEl.querySelector('.kopf__in').offsetHeight+'px');}
kopfHoehe();window.addEventListener('resize',kopfHoehe);
/* Einstellungsfeld: hängt unter dem Symbol, scrollt mit der Seite weg (nicht mit dem Kopf mit) */
var aFeld=document.getElementById('a11y-feld'),aKnopf=document.getElementById('a11y-knopf');
if(aFeld){document.body.appendChild(aFeld);}
function feldPlatzieren(){
  if(!aFeld||aFeld.hidden||!aKnopf)return;
  var r=aKnopf.getBoundingClientRect(),k=kopfEl?kopfEl.getBoundingClientRect():{bottom:r.bottom};
  var w=aFeld.offsetWidth,vw=document.documentElement.clientWidth;
  var links=Math.min(Math.max(12,r.right-w),vw-w-12);
  aFeld.style.left=Math.max(12,links)+'px';
  aFeld.style.top=(window.scrollY+k.bottom+8)+'px';
}
window.addEventListener('resize',feldPlatzieren);
window.addEventListener('scroll',function(){
  if(!aFeld||aFeld.hidden)return;
  var r=aFeld.getBoundingClientRect(),k=kopfEl?kopfEl.getBoundingClientRect().bottom:0;
  if(r.bottom<k+10){aFeld.hidden=true;if(aKnopf)aKnopf.setAttribute('aria-expanded','false');}
},{passive:true});
/* ---------- Klappfelder: Menü und Barrierefreiheit ---------- */
var felder=[['menue-knopf','menue-feld'],['a11y-knopf','a11y-feld']];
function zu(ausser){felder.forEach(function(p){if(p[0]===ausser)return;var k=document.getElementById(p[0]),f=document.getElementById(p[1]);if(k&&f){k.setAttribute('aria-expanded','false');f.hidden=true;}});}
felder.forEach(function(p){
  var k=document.getElementById(p[0]),f=document.getElementById(p[1]);if(!k||!f)return;
  k.addEventListener('click',function(e){e.stopPropagation();var auf=k.getAttribute('aria-expanded')==='true';zu(p[0]);k.setAttribute('aria-expanded',auf?'false':'true');f.hidden=auf;if(!auf&&f===aFeld)feldPlatzieren();if(!auf){var z=f.querySelector('button,a');if(z&&p[0]==='a11y-knopf')z.focus();}});
  f.addEventListener('click',function(e){e.stopPropagation();if(e.target.closest('a'))zu();});
});
document.addEventListener('click',function(){zu();});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){var offen=felder.filter(function(p){return document.getElementById(p[0])&&document.getElementById(p[0]).getAttribute('aria-expanded')==='true'})[0];zu();if(offen)document.getElementById(offen[0]).focus();}});
$$('[data-schliessen]').forEach(function(b){b.addEventListener('click',function(){zu();var k=document.getElementById('a11y-knopf');if(k)k.focus();})});

/* ---------- Barrierefreiheit: Schalter an/aus ---------- */
var gespeichert={};try{gespeichert=JSON.parse(localStorage.getItem('stp-a11y')||'{}')}catch(e){}
function speichern(){try{localStorage.setItem('stp-a11y',JSON.stringify(gespeichert))}catch(e){}}
function zeige(b,an){b.setAttribute('aria-pressed',an?'true':'false');var z=b.querySelector('.schalter__zustand');if(z)z.textContent=an?'an':'aus';}
$$('.schalter[data-klasse]').forEach(function(b){
  var k=b.getAttribute('data-klasse');zeige(b,html.classList.contains(k));
  b.addEventListener('click',function(){var an=!html.classList.contains(k);html.classList.toggle(k,an);gespeichert[k]=an;speichern();zeige(b,an);kopfHoehe();feldPlatzieren();});
});

/* ---------- Vorlesen ---------- */
var vk=document.getElementById('vorlesen-knopf'),leiste=document.getElementById('vorlesen-leiste'),vt=document.getElementById('vorlesen-text');
var liest=false,warteschlange=[],aktuell=null;
function vorlesenAus(){liest=false;warteschlange=[];if(window.speechSynthesis)speechSynthesis.cancel();if(aktuell)aktuell.classList.remove('vorgelesen');aktuell=null;if(leiste)leiste.hidden=true;if(vk)zeige(vk,false);}
function naechsterBlock(){
  if(aktuell)aktuell.classList.remove('vorgelesen');
  if(!liest||!warteschlange.length){vorlesenAus();return;}
  aktuell=warteschlange.shift();
  var t=(aktuell.innerText||'').replace(/\s+/g,' ').trim();if(!t){naechsterBlock();return;}
  aktuell.classList.add('vorgelesen');
  var r=aktuell.getBoundingClientRect();if(r.top<80||r.bottom>window.innerHeight)aktuell.scrollIntoView({block:'center',behavior:html.classList.contains('ruhig')?'auto':'smooth'});
  var u=new SpeechSynthesisUtterance(t);u.lang='de-DE';u.rate=.95;
  var stimmen=speechSynthesis.getVoices().filter(function(v){return /^de/i.test(v.lang)});if(stimmen.length)u.voice=stimmen[0];
  u.onend=naechsterBlock;u.onerror=naechsterBlock;speechSynthesis.speak(u);
}
if(vk){vk.addEventListener('click',function(){
  if(liest){vorlesenAus();return;}
  if(!('speechSynthesis' in window)){alert('Ihr Browser kann leider nicht vorlesen.');return;}
  var bloecke=$$('main h1, main h2, main h3, main p, main li.plan__tag, main .naechste li').filter(function(el){return el.offsetParent!==null&&!el.closest('[hidden]')&&!el.closest('li.plan__tag p')});
  bloecke=bloecke.filter(function(el){return !bloecke.some(function(o){return o!==el&&o.contains(el)})});
  var start=0;for(var i=0;i<bloecke.length;i++){if(bloecke[i].getBoundingClientRect().bottom>90){start=i;break;}}
  warteschlange=bloecke.slice(start);liest=true;zeige(vk,true);zu();if(leiste){leiste.hidden=false;vt.textContent='Die Seite wird vorgelesen.';}
  naechsterBlock();
});}
var stopp=document.getElementById('vorlesen-stopp');if(stopp)stopp.addEventListener('click',vorlesenAus);

/* ---------- Gottesdienste ---------- */
var ORTE={petronilla:'Pfarrkirche St. Petronilla',michael:'St. Michael, Bilk',marienheim:'Marienheim',elisabeth:'Caritas-Elisabethstift'};
/* Gottesdienstordnung der Woche (Quelle: Pfarrbüro). Spalten: Datum, Uhrzeit, Ort, Gottesdienst, 'live' oder '', Zelebrant (optional).
   Messintentionen werden hier nie eingetragen. */
var ORDNUNG={von:new Date(2026,11,12,0,0),bis:new Date(2026,11,19,12,0),text:'12. bis 19. Dezember',eintraege:[
 ['2026-12-12','09:00','petronilla','Heilige Messe'],
 ['2026-12-12','17:00','petronilla','Vorabendmesse'],
 ['2026-12-13','08:00','petronilla','Heilige Messe'],
 ['2026-12-13','09:30','michael','Heilige Messe'],
 ['2026-12-13','11:00','petronilla','Heilige Messe','live'],
 ['2026-12-13','16:30','petronilla','Mitsing-Adventskonzert der Feuerwehr Wettringen'],
 ['2026-12-14','10:00','marienheim','Wortgottesdienst'],
 ['2026-12-15','10:15','elisabeth','Heilige Messe'],
 ['2026-12-17','19:30','petronilla','Heilige Messe'],
 ['2026-12-18','19:00','petronilla','Beichtgelegenheit'],
 ['2026-12-19','09:00','petronilla','Heilige Messe']
]};
/* Besondere Termine außerhalb der Ordnung */
var BESONDERS={};
/* Regelmäßige Zeiten (Quelle: Seite „Gottesdienstzeiten“) – Tag: 0=So … 6=Sa */
var REGEL=[
 [6,'09:00','petronilla','Heilige Messe'],
 [6,'17:00','petronilla','Vorabendmesse'],
 [0,'08:00','petronilla','Heilige Messe'],
 [0,'09:30','michael','Heilige Messe'],
 [0,'11:00','petronilla','Heilige Messe','live'],
 [1,'10:00','marienheim','Heilige Messe'],
 [2,'10:00','elisabeth','Heilige Messe'],
 [3,'14:30','michael','Heilige Messe','erster'],
 [4,'19:30','petronilla','Heilige Messe mit Totengedenken'],
 [5,'08:00','petronilla','Heilige Messe am Herz-Jesu-Freitag','erster']
];
var TAGE=['Sonntag','Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag'];
var MONATE=['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'];
function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function mitZeit(tag,zeit){var p=zeit.split(':');var d=new Date(tag);d.setHours(+p[0],+p[1],0,0);return d;}
function gottesdiensteAm(tag){
  var start=new Date(tag);start.setHours(0,0,0,0);var key=iso(start),liste=[];
  ORDNUNG.eintraege.forEach(function(e){if(e[0]===key)liste.push({zeit:mitZeit(start,e[1]),t:e[1],ort:e[2],was:e[3],live:e[4]==='live',zel:e[5]||''})});
  REGEL.forEach(function(r){
    if(r[0]!==start.getDay())return;if(r[4]==='erster'&&start.getDate()>7)return;
    var z=mitZeit(start,r[1]);if(z>=ORDNUNG.von&&z<ORDNUNG.bis)return;
    var b=BESONDERS[key+' '+r[1]];
    if(b)liste.push({zeit:z,t:r[1],ort:b[0],was:b[1],live:b[2]==='live'});
    else liste.push({zeit:z,t:r[1],ort:r[2],was:r[3],live:r[4]==='live'});
  });
  liste.sort(function(a,b){return a.zeit-b.zeit});return liste;
}
var jetzt=new Date();
try{var testzeit=new URLSearchParams(location.search).get('testzeit');if(testzeit)jetzt=new Date(testzeit);}catch(e){}
function tagName(d){var h=new Date(jetzt);h.setHours(0,0,0,0);var x=new Date(d);x.setHours(0,0,0,0);var diff=Math.round((x-h)/864e5);if(diff===0)return 'Heute';if(diff===1)return 'Morgen';return TAGE[d.getDay()];}
function datumKurz(d){return d.getDate()+'. '+MONATE[d.getMonth()];}
var ortFilter='alle';
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}

function naechste(){
  var ol=document.getElementById('naechste-liste');if(!ol)return;
  var out=[],tag=new Date(jetzt);
  for(var i=0;i<14&&out.length<3;i++){gottesdiensteAm(tag).forEach(function(g){if(out.length<3&&g.zeit.getTime()+45*60000>jetzt.getTime())out.push(g)});tag.setDate(tag.getDate()+1);}
  ol.innerHTML=out.map(function(g){var laeuft=g.zeit<=jetzt;return '<li><span class="naechste__tag">'+tagName(g.zeit)+'<small>'+datumKurz(g.zeit)+'</small></span><span class="naechste__was"><span class="naechste__zeit">'+g.t+'</span>'+esc(g.was)+(laeuft?'<span class="marker">läuft gerade</span>':'')+(g.live?'<span class="marker marker--blau">Livestream</span>':'')+'<span class="naechste__ort">'+ORTE[g.ort]+(g.zel?' · '+esc(g.zel):'')+'</span></span></li>'}).join('');
}
function planWoche(){
  var ul=document.getElementById('plan-woche-liste');if(!ul)return;
  var tag=new Date(jetzt),rows=[];
  for(var i=0;i<7;i++){
    var g=gottesdiensteAm(tag).filter(function(x){return ortFilter==='alle'||x.ort===ortFilter});
    var heute=i===0;
    rows.push('<li class="plan__tag'+(heute?' heute':'')+'"><span class="plan__datum">'+tagName(tag)+(tagName(tag)!==TAGE[tag.getDay()]?', '+TAGE[tag.getDay()]:'')+'<small>'+datumKurz(tag)+'</small></span>'+
      (g.length?'<ul class="plan__eintraege">'+g.map(function(x){return '<li'+(heute&&x.zeit.getTime()+45*60000<jetzt.getTime()?' class="vorbei"':'')+'><span class="plan__zeit">'+x.t+'</span><span>'+esc(x.was)+(x.live?' <span class="marker marker--blau">Livestream</span>':'')+'<br><span class="plan__ort">'+ORTE[x.ort]+(x.zel?' · Zelebrant: '+esc(x.zel):'')+'</span></span></li>'}).join('')+'</ul>':'<span class="plan__ort">Kein Gottesdienst'+(ortFilter==='alle'?'':' an diesem Ort')+'</span>')+'</li>');
    tag.setDate(tag.getDate()+1);
  }
  ul.innerHTML=rows.join('');
}
function planRegel(){
  var ul=document.getElementById('plan-regel-liste');if(!ul)return;
  var reihe=[6,0,1,2,3,4,5],namen={6:'Samstag',0:'Sonntag',1:'Montag',2:'Dienstag',3:'Mittwoch',4:'Donnerstag',5:'Freitag'};
  ul.innerHTML=reihe.map(function(t){
    var g=REGEL.filter(function(r){return r[0]===t&&(ortFilter==='alle'||r[2]===ortFilter)});
    return '<li class="plan__tag"><span class="plan__datum">'+namen[t]+(t===6?'<small>Vormittag und Vorabend</small>':'')+'</span>'+(g.length?'<ul class="plan__eintraege">'+g.map(function(r){return '<li><span class="plan__zeit">'+r[1]+'</span><span>'+esc(r[3])+(r[4]==='erster'?' <small>(nur am ersten '+namen[t]+' im Monat)</small>':'')+(r[4]==='live'?' <span class="marker marker--blau">Livestream</span>':'')+'<br><span class="plan__ort">'+ORTE[r[2]]+'</span></span></li>'}).join('')+'</ul>':'<span class="plan__ort">Kein regelmäßiger Gottesdienst'+(ortFilter==='alle'?'':' an diesem Ort')+'</span>')+'</li>';
  }).join('');
}
function planStand(){var s=document.getElementById('plan-stand');if(!s)return;
  s.textContent=jetzt<ORDNUNG.bis?'Stand: Gottesdienstordnung vom '+ORDNUNG.text+'. Danach folgen die regelmäßigen Zeiten.':'Die Gottesdienstordnung für diese Woche ist noch nicht eingetragen. Angezeigt sind die regelmäßigen Zeiten, an Feiertagen kann es Änderungen geben.';}
/* Livestream-Leiste: ab dem Vortag bis eine Stunde nach Ende der Messe */
function liveLeiste(){
  var l=document.getElementById('live-leiste'),tx=document.getElementById('live-text');if(!l||!tx)return;
  var tag=new Date(jetzt);tag.setDate(tag.getDate()-1);var treffer=null;
  for(var i=0;i<3&&!treffer;i++){gottesdiensteAm(tag).forEach(function(g){if(treffer||!g.live)return;
    var ab=new Date(g.zeit);ab.setDate(ab.getDate()-1);ab.setHours(0,0,0,0);var ende=g.zeit.getTime()+75*60000;
    if(jetzt>=ab&&jetzt.getTime()<ende+60*60000)treffer={g:g,ende:ende};});tag.setDate(tag.getDate()+1);}
  if(!treffer){l.hidden=true;return;}
  var g=treffer.g,t0=g.zeit.getTime(),n=jetzt.getTime(),wort;
  l.classList.toggle('live--jetzt',n>=t0-10*60000&&n<treffer.ende);
  if(n>=t0-10*60000&&n<treffer.ende)wort='Jetzt live: '+g.was+' aus der Pfarrkirche';
  else if(n>=treffer.ende)wort='Livestream von heute zum Nachschauen: '+g.was;
  else wort='Livestream '+tagName(g.zeit).replace('Heute','heute').replace('Morgen','morgen').replace(/^(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)$/,'am $1')+', '+g.t+' Uhr: '+g.was;
  tx.textContent=wort;l.hidden=false;
}
naechste();planWoche();planRegel();planStand();liveLeiste();
setInterval(function(){if(!testzeit)jetzt=new Date();naechste();liveLeiste();},60000);
$$('#ort-filter .chip').forEach(function(b){b.addEventListener('click',function(){ortFilter=b.getAttribute('data-ort');$$('#ort-filter .chip').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});planWoche();planRegel();})});
var tabs=$$('.reiter [role=tab]');
tabs.forEach(function(t,i){
  t.addEventListener('click',function(){waehle(t)});
  t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){var n=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];waehle(n);n.focus();}});
});
function waehle(t){tabs.forEach(function(x){var an=x===t;x.setAttribute('aria-selected',an?'true':'false');x.tabIndex=an?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!an;});}

/* ---------- Beiträge filtern ---------- */
function filterBeitraege(gr){$$('#strom .beitrag').forEach(function(a){var g=a.getAttribute('data-gruppe');a.hidden=!(gr==='alle'||g===gr);});}
$$('#beitrag-filter .chip').forEach(function(b){b.addEventListener('click',function(){$$('#beitrag-filter .chip').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});filterBeitraege(b.getAttribute('data-gruppe'));})});

/* ---------- Beitrag selbst schreiben (Demo) ---------- */
var editor=document.getElementById('editor'),eAuf=document.getElementById('editor-auf'),eZu=document.getElementById('editor-zu');
if(editor&&eAuf){
  eAuf.addEventListener('click',function(){var auf=editor.hidden;editor.hidden=!auf;eAuf.setAttribute('aria-expanded',auf?'true':'false');if(auf){editor.scrollIntoView({block:'start',behavior:html.classList.contains('ruhig')?'auto':'smooth'});setTimeout(function(){document.getElementById('e-titel').focus({preventScroll:true})},400);}});
  eZu.addEventListener('click',function(){editor.hidden=true;eAuf.setAttribute('aria-expanded','false');eAuf.focus();});
  var grp=$$('#editor-gruppe .chip');grp.forEach(function(b){b.addEventListener('click',function(){grp.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')})})});
  var foto=document.getElementById('e-foto'),fotoUrl=null;
  foto.addEventListener('change',function(){var f=foto.files&&foto.files[0];document.getElementById('e-foto-name').textContent=f?f.name:'Kein Foto gewählt';if(fotoUrl)URL.revokeObjectURL(fotoUrl);fotoUrl=f?URL.createObjectURL(f):null;});
  editor.addEventListener('submit',function(e){
    e.preventDefault();
    var titel=document.getElementById('e-titel').value.trim(),fe=document.getElementById('e-titel-fehler');
    if(!titel){fe.hidden=false;document.getElementById('e-titel').setAttribute('aria-invalid','true');document.getElementById('e-titel').focus();return;}
    fe.hidden=true;document.getElementById('e-titel').removeAttribute('aria-invalid');
    var g=grp.filter(function(x){return x.getAttribute('aria-pressed')==='true'})[0]||grp[0];
    var text=document.getElementById('e-text').value.trim(),datum=document.getElementById('e-datum').value;
    var a=document.createElement('article');a.className='beitrag beitrag--vorschau';a.setAttribute('data-gruppe',g.getAttribute('data-gruppe'));a.style.setProperty('--farbe','var(--blau-text)');a.tabIndex=-1;
    var d=datum?new Date(datum+'T12:00'):null;
    a.innerHTML='<span class="beitrag__beispiel">Ihre Vorschau</span>'+(fotoUrl?'<div class="beitrag__bild"><img src="'+fotoUrl+'" alt="Ihr Foto zum Beitrag"></div>':'')+'<div class="beitrag__text"><p class="beitrag__von"><i aria-hidden="true"></i>'+esc(g.getAttribute('data-wert'))+'</p><h3>'+esc(titel)+'</h3>'+(text?'<p>'+esc(text).replace(/\n/g,'<br>')+'</p>':'')+(d?'<p class="beitrag__termin"><svg aria-hidden="true"><use href="#i-kalender"/></svg>'+TAGE[d.getDay()]+', '+datumKurz(d)+' '+d.getFullYear()+'</p>':'')+'</div>';
    var strom=document.getElementById('strom');strom.insertBefore(a,strom.children[1]||null);
    $$('#beitrag-filter .chip').forEach(function(x){x.setAttribute('aria-pressed',x.getAttribute('data-gruppe')==='alle'?'true':'false')});filterBeitraege('alle');
    document.getElementById('editor-erfolg').hidden=false;
    setTimeout(function(){a.scrollIntoView({block:'center',behavior:html.classList.contains('ruhig')?'auto':'smooth'});a.focus({preventScroll:true});},150);
  });
}

/* ---------- Termine: Vergangenes ausblenden, Kalenderdatei ---------- */
function icsDatum(s,ganz){var d=new Date(s);if(ganz)return iso(d).replace(/-/g,'');return iso(d).replace(/-/g,'')+'T'+('0'+d.getHours()).slice(-2)+('0'+d.getMinutes()).slice(-2)+'00';}
$$('#termine-liste .termin').forEach(function(li){
  var ende=new Date(li.getAttribute('data-ende'));if(ende<jetzt){li.hidden=true;li.style.display='none';return;}
  li.querySelector('button').addEventListener('click',function(){
    var ganz=li.hasAttribute('data-ganztags'),s=li.getAttribute('data-start'),e=li.getAttribute('data-ende');
    var dtEnde=ganz?(function(){var x=new Date(s);x.setDate(x.getDate()+1);return iso(x).replace(/-/g,'')})():icsDatum(e);
    var ics=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//St. Petronilla Wettringen//Entwurf//DE','BEGIN:VEVENT','UID:'+s.replace(/\W/g,'')+'@petronilla-entwurf','DTSTAMP:'+new Date().toISOString().replace(/[-:]/g,'').slice(0,15)+'Z',
      (ganz?'DTSTART;VALUE=DATE:'+icsDatum(s,true):'DTSTART;TZID=Europe/Berlin:'+icsDatum(s)),(ganz?'DTEND;VALUE=DATE:'+dtEnde:'DTEND;TZID=Europe/Berlin:'+dtEnde),
      'SUMMARY:'+li.getAttribute('data-titel'),'LOCATION:'+li.getAttribute('data-ort').replace(/,/g,'\\,'),'END:VEVENT','END:VCALENDAR'].join('\r\n');
    var blob=new Blob([ics],{type:'text/calendar;charset=utf-8'}),a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=li.getAttribute('data-titel').replace(/[^\wäöüÄÖÜß-]+/g,'-')+'.ics';document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500);
  });
});

/* ---------- Gruppen filtern ---------- */
$$('#gruppen-filter .chip').forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-kat');$$('#gruppen-filter .chip').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});$$('#gruppen-liste .gruppe').forEach(function(g){g.hidden=!(k==='alle'||(' '+g.getAttribute('data-kat')+' ').indexOf(' '+k+' ')>-1)})})});

/* ---------- Anliegen → Formular ---------- */
var kfChips=$$('#kf-anliegen .chip');
/* Hilfszeilen für Anliegen, die bestimmte Angaben brauchen (nur solange nichts Eigenes im Feld steht) */
var VORLAGEN={'Messintention':'Für wen oder welches Anliegen: \nGewünschter Tag und Uhrzeit: \nKirche (St. Petronilla oder St. Michael): ','Raum im Pfarrzentrum':'Anlass: \nTag und Uhrzeit: \nAnzahl der Personen: '};
function vorlage(name){var f=document.getElementById('kf-text');if(!f)return;var leer=!f.value.trim()||Object.keys(VORLAGEN).some(function(k){return f.value===VORLAGEN[k]});if(leer)f.value=VORLAGEN[name]||'';}
function anliegenWaehlen(name){vorlage(name);kfChips.forEach(function(x){x.setAttribute('aria-pressed',x.textContent.trim()===name?'true':'false')});}
kfChips.forEach(function(b){b.addEventListener('click',function(){anliegenWaehlen(b.textContent.trim())})});
$$('[data-anliegen]').forEach(function(b){b.addEventListener('click',function(e){var n=b.getAttribute('data-anliegen');anliegenWaehlen(n);if(b.tagName==='BUTTON'){var f=document.getElementById('nachricht');f.scrollIntoView({block:'start',behavior:html.classList.contains('ruhig')?'auto':'smooth'});setTimeout(function(){document.getElementById('kf-weg').focus({preventScroll:true})},450);}})});
var kf=document.getElementById('kontakt-form');
if(kf){kf.addEventListener('submit',function(e){e.preventDefault();var w=document.getElementById('kf-weg'),f=document.getElementById('kf-weg-fehler');
  if(!w.value.trim()){f.hidden=false;w.setAttribute('aria-invalid','true');w.focus();return;}
  f.hidden=true;w.removeAttribute('aria-invalid');
  var an=kfChips.filter(function(x){return x.getAttribute('aria-pressed')==='true'})[0],anl=an?an.textContent.trim():'Andere Frage';
  var name=document.getElementById('kf-name').value.trim(),text=document.getElementById('kf-text').value.trim();
  var body='Anliegen: '+anl+'\nName: '+(name||'-')+'\nTelefon oder E-Mail: '+w.value.trim()+'\n\n'+text;
  window.location.href='mailto:stpetronilla-wettringen@bistum-muenster.de?subject='+encodeURIComponent('Anfrage über die Website: '+anl)+'&body='+encodeURIComponent(body);
  document.getElementById('kf-erfolg').hidden=false;});}
try{var pa=new URLSearchParams(location.search).get('anliegen');if(pa&&kfChips.length)anliegenWaehlen(pa);}catch(e){}

/* ---------- Pfarrbüro: jetzt geöffnet? ---------- */
var ZEITEN={1:[[9,0,12,0]],3:[[9,0,12,0]],4:[[15,0,17,0]]};
function bueroStatus(){
  var s=document.getElementById('buero-status');if(!s)return;
  var d=new Date(),t=d.getDay(),m=d.getHours()*60+d.getMinutes(),offen=false;
  (ZEITEN[t]||[]).forEach(function(z){if(m>=z[0]*60+z[1]&&m<z[2]*60+z[3])offen=z;});
  var text;
  if(offen){text='Jetzt geöffnet bis '+offen[2]+' Uhr';}
  else{for(var i=0;i<8;i++){var x=new Date(d);x.setDate(d.getDate()+i);var zt=ZEITEN[x.getDay()];if(!zt)continue;var z=zt[0];if(i===0&&m>=z[0]*60)continue;text='Geschlossen · wieder '+(i===0?'heute':i===1?'morgen':'am '+TAGE[x.getDay()])+' ab '+z[0]+' Uhr';break;}}
  s.classList.toggle('offen',!!offen);s.querySelector('span').textContent=text;
  $$('#buero-zeiten [data-tag]').forEach(function(el){el.classList.toggle('heute',+el.getAttribute('data-tag')===t)});
}
bueroStatus();setInterval(bueroStatus,60000);

/* ---------- Direktlink auf einen Abschnitt: sicher ankommen, auch wenn Bilder und Plan noch nachladen ---------- */
if(location.hash.length>1){(function(){
  var ziel=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(!ziel)return;var frei=false;
  function hin(){if(!frei)ziel.scrollIntoView({block:'start',behavior:'instant'});}
  ['wheel','touchstart','keydown','mousedown'].forEach(function(n){window.addEventListener(n,function(){frei=true},{passive:true,once:true})});
  hin();window.addEventListener('load',hin);[150,500,1200,2200].forEach(function(ms){setTimeout(hin,ms)});
})();}

/* ---------- Ruhiges Einblenden ---------- */
var els=$$('.einblenden');
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('sichtbar');io.unobserve(e.target);}})},{rootMargin:'0px 0px -6% 0px'});els.forEach(function(el){io.observe(el)});}
else els.forEach(function(el){el.classList.add('sichtbar')});
})();
