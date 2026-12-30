/*! IlmuAlam Quran Home v3.3 | © ilmualam.com | dependency-free, delegated events, chunked rendering */
(()=>{"use strict";
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={
  get(k,d){try{const v=localStorage.getItem("ilmq:"+k);return v==null?d:JSON.parse(v)}catch{return d}},
  set(k,v){try{localStorage.setItem("ilmq:"+k,JSON.stringify(v))}catch{}}
};
const reduced=matchMedia("(prefers-reduced-motion: reduce)").matches;
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const norm=s=>String(s).toLowerCase().replace(/[\s\-'’`‘.]/g,"");
const QARI=[["Alafasy_128kbps","M. R. Alafasy"],["Abdurrahmaan_As-Sudais_192kbps","A. R. As-Sudais"],["Husary_128kbps","M. K. Al-Husary"],["Abdul_Basit_Murattal_192kbps","Abdul Basit"],["Ghamadi_40kbps","S. Al-Ghamadi"]];
const fmt=s=>Number.isFinite(s)&&s>=0?`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,"0")}`:"0:00";
let toastEl,toastT;
function toast(m){
  toastEl=toastEl||Object.assign(document.body.appendChild(document.createElement("div")),{className:"toast",role:"status"});
  toastEl.textContent=m;toastEl.classList.add("on");clearTimeout(toastT);toastT=setTimeout(()=>toastEl.classList.remove("on"),1800);
}

/* ---------- theme (html[data-theme]; the reader mirrors it via .ilmq[data-mode]) ---------- */
const root=document.documentElement,themeBtn=$("#theme");
const icon={auto:"🌓",light:"☀️",dark:"🌙"};
function setTheme(t,save){
  t==="auto"?root.removeAttribute("data-theme"):root.setAttribute("data-theme",t);
  if(themeBtn){themeBtn.textContent=icon[t];themeBtn.setAttribute("aria-label","Tema: "+({auto:"automatik",light:"cerah",dark:"gelap"}[t]))}
  const rq=$("#rq");if(rq)t==="auto"?rq.removeAttribute("data-mode"):rq.dataset.mode=t;
  if(save)store.set("theme",t);
}
setTheme(store.get("theme","auto"));
themeBtn?.addEventListener("click",()=>{const c=store.get("theme","auto");setTheme(c==="auto"?"light":c==="light"?"dark":"auto",true)});

/* ---------- surah list ---------- */
const grid=$("#grid"),cards=grid?$$(".sc",grid):[],search=$("#q"),count=$("#cnt"),none=$("#none");
let filter="all",timer=0;
const POP=new Set((grid?.dataset.pop||"").split(",").map(Number));
function applyFilter(){
  const q=norm(search?.value||"");let shown=0;
  for(const c of cards){
    const n=+c.dataset.n,t=c.dataset.t;
    const ok=(filter==="all"||(filter==="makki"&&t==="k")||(filter==="madani"&&t==="d")||(filter==="juz30"&&n>=78)||(filter==="pop"&&POP.has(n)))&&(!q||c.dataset.q.includes(q));
    if(c.hidden===ok)c.hidden=!ok;
    if(ok)shown++;
  }
  if(count)count.textContent=shown===cards.length?"Menunjukkan semua 114 surah":`Menunjukkan ${shown} daripada 114 surah`;
  if(none)none.hidden=shown>0;
}
search?.addEventListener("input",()=>{clearTimeout(timer);timer=setTimeout(applyFilter,90)});
$(".chips")?.addEventListener("click",e=>{
  const b=e.target.closest("button[data-f]");if(!b)return;
  filter=b.dataset.f;$$(".chips button").forEach(x=>x.setAttribute("aria-pressed",x===b?"true":"false"));applyFilter();
});

/* ---------- reader (markup + styles = quran.min.css widget) ---------- */
let dlg,rq,verses=[],cur=0,sNo=0,audio,pushed=false,autoNext=store.get("auto",true),view=store.get("view","all"),prevTitle=document.title,loadId=0,renderToken=0,raf=0,activeEl=null;
const info=n=>{const c=cards[n-1];return c&&{n,ar:c.dataset.ar,name:c.dataset.name,mean:c.dataset.mean,ayat:+c.dataset.ayat,meta:c.dataset.meta}};
const baseUrl=()=>location.origin+location.pathname;
const ayahLink=(s,a)=>`${baseUrl()}#surah-${s}-ayat-${a}`;

function build(){
  dlg=document.createElement("dialog");dlg.className="rd";dlg.setAttribute("aria-labelledby","rt");
  dlg.innerHTML=`<div class="ilmq" id="rq" data-surah="1">
<div class="hdr"><h2 id="rt"></h2><div class="ms" id="rm"></div><div class="meta" id="rmeta"></div></div>
<div class="player"><button class="pp" type="button" data-a="play" aria-label="Mainkan bacaan">▶</button>
<div class="info"><div class="bar" data-a="seek" aria-hidden="true"><i></i></div><div class="tmeta"><span id="rlab">Ayat 1</span><span id="rtime">0:00</span></div></div>
<select id="qs" aria-label="Pilih qari">${QARI.map(q=>`<option value="${q[0]}">${q[1]}</option>`).join("")}</select>
<button class="chip x" type="button" data-a="close" aria-label="Tutup pembaca" title="Tutup">✕</button></div>
<nav class="tools" aria-label="Kawalan paparan"><div class="tabs" role="group" aria-label="Paparan teks">${[["all","Semua"],["ar","Arab"],["rumi","Rumi"],["ms","Melayu"]].map(v=>`<button class="tab" type="button" data-v="${v[0]}" aria-pressed="false">${v[1]}</button>`).join("")}</div>
<div class="act"><button class="chip" type="button" data-a="prev">‹ Surah</button><button class="chip" type="button" data-a="next">Surah ›</button></div></nav>
<details class="set"><summary>Tetapan bacaan</summary><div class="row"><label>Saiz Arab <input id="fz" type="range" min="24" max="60" step="2"></label><label><input id="an" type="checkbox"> Main ayat seterusnya</label></div></details>
<div class="verses" id="rv" tabindex="-1"></div></div>`;
  document.body.appendChild(dlg);
  rq=$("#rq",dlg);
  const t=store.get("theme","auto");if(t!=="auto")rq.dataset.mode=t;
  const qs=$("#qs",dlg),fz=$("#fz",dlg),an=$("#an",dlg);
  qs.value=store.get("qari","Alafasy_128kbps");
  fz.value=store.get("fz",34);rq.style.setProperty("--fzA",fz.value+"px");
  an.checked=autoNext;setView(view);
  qs.addEventListener("change",()=>{store.set("qari",qs.value);if(audio&&!audio.paused)play(cur)});
  fz.addEventListener("input",()=>{rq.style.setProperty("--fzA",fz.value+"px");store.set("fz",+fz.value)},{passive:true});
  an.addEventListener("change",()=>{autoNext=an.checked;store.set("auto",autoNext)});
  dlg.addEventListener("click",onClick);
  dlg.addEventListener("close",onClose);
}
function setView(v){
  view=v;rq.dataset.v=v;store.set("view",v);
  $$(".tab",rq).forEach(b=>b.setAttribute("aria-pressed",b.dataset.v===v?"true":"false"));
}
const bms=()=>new Set(store.get("bm",[]));
function onClick(e){
  const bar=e.target.closest('[data-a="seek"]');
  if(bar&&audio&&audio.duration){const r=bar.getBoundingClientRect();audio.currentTime=Math.max(0,Math.min(1,(e.clientX-r.left)/r.width))*audio.duration;return}
  const t=e.target.closest("[data-a],[data-v],[data-k]");if(!t)return;
  if(t.dataset.v)return setView(t.dataset.v);
  const a=t.dataset.a;
  if(a==="close")return closeReader();
  if(a==="prev"||a==="next"){const n=sNo+(a==="next"?1:-1);if(n>=1&&n<=114){history.replaceState(null,"","#surah-"+n);openSurah(n)}return}
  if(a==="play")return togglePlay();
  const card=t.closest(".v");if(!card)return;
  const i=+card.dataset.i,k=t.dataset.k;
  if(k==="play")return play(i);
  if(k==="copy"){const v=verses[i];return copy(`${info(sNo).name} (${sNo}:${i+1})\n${v.arabic}\n${v.rumi?"Rumi: "+v.rumi+"\n":""}Maksud: ${v.translation}\n${ayahLink(sNo,i+1)}\n— ilmualam.com`,"Ayat disalin ✓")}
  if(k==="share"){const d={title:`${info(sNo).name} ayat ${i+1}`,text:verses[i].translation,url:ayahLink(sNo,i+1)};if(navigator.share)return navigator.share(d).catch(()=>{});return copy(d.url,"Pautan ayat disalin ✓")}
  if(k==="bm"){const s=bms(),id=sNo+":"+(i+1),on=!s.has(id);on?s.add(id):s.delete(id);store.set("bm",[...s]);t.setAttribute("aria-pressed",on);t.classList.toggle("on",on);t.textContent=on?"★":"☆";toast(on?"Ditanda ★":"Tanda dibuang");remember(i)}
}
async function copy(text,msg){
  try{await navigator.clipboard.writeText(text)}
  catch{const ta=Object.assign(document.createElement("textarea"),{value:text});ta.style.cssText="position:fixed;opacity:0";document.body.appendChild(ta);ta.select();try{document.execCommand("copy")}catch{}ta.remove()}
  toast(msg);
}
function remember(i){store.set("last",{s:sNo,a:i+1});showResume()}

async function openSurah(n,ayat){
  if(!info(n))return;
  if(!dlg)build();
  const id=++loadId;stopAudio();
  sNo=n;const m=info(n);rq.dataset.surah=n;
  $("#rt",dlg).textContent=`${n}. ${m.name} · ${m.ar}`;
  $("#rm",dlg).textContent=m.mean;
  $("#rmeta",dlg).innerHTML=[`${m.ayat} ayat`,...m.meta.split(" · ")].map(x=>`<span class="pill">${esc(x)}</span>`).join("");
  $("#rlab",dlg).textContent="Ayat 1";$("#rtime",dlg).textContent="0:00";setBar(0);
  $('[data-a="prev"]',dlg).disabled=n===1;$('[data-a="next"]',dlg).disabled=n===114;
  const rv=$("#rv",dlg);rv.innerHTML='<p class="loading">Memuatkan surah…</p>';
  if(!dlg.open){prevTitle=document.title;dlg.showModal()}
  document.title=`Surah ${m.name} (${n}) – Baca Al-Quran Online | Ilmu Alam`;
  dlg.scrollTop=0;
  try{
    const r=await fetch(`data-surah/surah-${n}.json`);if(!r.ok)throw 0;
    const d=await r.json();if(id!==loadId)return;
    verses=d;cur=Math.max(0,Math.min(d.length-1,(ayat||1)-1));
    render(rv,ayat);
  }catch{if(id===loadId)rv.innerHTML=`<p class="loading" role="alert">Surah tidak dapat dimuatkan. Semak sambungan internet anda, kemudian <a href="#surah-${n}" data-retry>cuba lagi</a>.</p>`}
}
function vHTML(v,i,marks){
  const n=i+1,on=marks.has(sNo+":"+n);
  return `<article class="v" id="ayat-${n}" data-i="${i}"><div class="top"><a class="no" href="#surah-${sNo}-ayat-${n}" aria-label="Pautan ayat ${n}">${sNo}:${n}</a><div class="va" role="group" aria-label="Tindakan ayat ${n}"><button class="vbtn p" type="button" data-k="play" aria-label="Main ayat ${n}">▶</button><button class="vbtn" type="button" data-k="copy" aria-label="Salin ayat ${n}">Salin</button><button class="vbtn" type="button" data-k="share" aria-label="Kongsi ayat ${n}">Kongsi</button><button class="vbtn star${on?" on":""}" type="button" data-k="bm" aria-pressed="${on}" aria-label="Tanda ayat ${n}">${on?"★":"☆"}</button></div></div><div class="arab" lang="ar" dir="rtl">${esc(v.arabic)}</div>${v.rumi?`<p class="rumi" lang="ms">${esc(v.rumi)}</p>`:""}<p class="mal" lang="ms">${esc(v.translation)}</p></article>`;
}
function render(rv,ayat){
  const token=++renderToken,marks=bms(),CH=30;activeEl=null;
  rv.innerHTML=(sNo!==1&&sNo!==9?'<p class="bs" lang="ar" dir="rtl">بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ</p>':"")+'<div id="av" class="verses"></div>';
  const av=$("#av",rv),goTo=ayat&&ayat>1?ayat:0;let at=0,jumped=false;
  (function chunk(){
    if(token!==renderToken)return;
    const end=Math.min(verses.length,at+CH);let h="";
    for(;at<end;at++)h+=vHTML(verses[at],at,marks);
    av.insertAdjacentHTML("beforeend",h);
    if(goTo&&!jumped&&at>=goTo){jumped=true;requestAnimationFrame(()=>{const el=mark(goTo-1);if(!el)return;el.scrollIntoView({block:"start"});setTimeout(()=>{if(token===renderToken)el.scrollIntoView({block:"start"})},120)})}
    if(at<verses.length)setTimeout(chunk,0);
    else av.insertAdjacentHTML("afterend",`<div class="rf">${sNo>1?`<a href="#surah-${sNo-1}">‹ ${esc(info(sNo-1).name)}</a>`:"<span></span>"}<a href="https://wa.me/?text=${encodeURIComponent(`Jom baca & dengar Surah ${info(sNo).name}: ${baseUrl()}#surah-${sNo}`)}" target="_blank" rel="noopener nofollow">Kongsi WhatsApp</a>${sNo<114?`<a href="#surah-${sNo+1}">${esc(info(sNo+1).name)} ›</a>`:""}</div>`);
  })();
}
function mark(i){
  activeEl?.classList.remove("playing");
  activeEl=$("#ayat-"+(i+1),dlg);activeEl?.classList.add("playing");
  const l=$("#rlab",dlg);if(l)l.textContent=`Ayat ${i+1}`;
  return activeEl;
}

/* ---------- audio ---------- */
function setBar(p){const i=$(".bar i",dlg||document);if(i)i.style.transform=`scaleX(${p})`}
function paint(){
  raf=0;if(!audio||!audio.duration)return;
  setBar(audio.currentTime/audio.duration);
  $("#rtime",dlg).textContent=`${fmt(audio.currentTime)} / ${fmt(audio.duration)}`;
}
function ensureAudio(){
  if(audio)return audio;
  audio=new Audio();audio.preload="none";
  audio.addEventListener("timeupdate",()=>{if(!raf)raf=requestAnimationFrame(paint)},{passive:true});
  audio.addEventListener("ended",()=>{if(autoNext&&cur+1<verses.length)play(cur+1);else setPP(false)});
  audio.addEventListener("pause",()=>setPP(false));
  audio.addEventListener("playing",()=>setPP(true));
  audio.addEventListener("error",()=>{setPP(false);toast("Audio tidak dapat dimainkan.")});
  return audio;
}
function setPP(on){const b=dlg&&$('[data-a="play"]',dlg);if(b){b.textContent=on?"⏸":"▶";b.setAttribute("aria-label",on?"Jeda bacaan":"Mainkan bacaan")}}
function stopAudio(){if(audio){audio.pause();audio.removeAttribute("src");audio.load()}setPP(false)}
function play(i){
  if(i<0||i>=verses.length)return;
  cur=i;const a=ensureAudio(),q=$("#qs",dlg).value;
  a.src=`https://everyayah.com/data/${q}/${String(sNo).padStart(3,"0")}${String(i+1).padStart(3,"0")}.mp3`;
  const el=mark(i);
  el?.scrollIntoView({block:"center",behavior:reduced?"auto":"smooth"});
  a.play().catch(()=>toast("Tekan ▶ untuk mula."));
  remember(i);
  if("mediaSession" in navigator){try{navigator.mediaSession.metadata=new MediaMetadata({title:`${info(sNo).name} · Ayat ${i+1}`,artist:$("#qs",dlg).selectedOptions[0].textContent,album:"Al-Quran Online – ilmualam.com"})}catch{}}
}
function togglePlay(){
  if(!audio||!audio.src)return play(cur);
  audio.paused?audio.play().catch(()=>{}):audio.pause();
}

/* ---------- routing ---------- */
const RE=/^#surah-(\d{1,3})(?:-ayat-(\d{1,3}))?$/;
/* Landed here from another page on this site (e.g. an article's "Al-A'raf 7:73" ref): ✕ returns to that page, not the homepage. */
const backTo=(()=>{try{const r=new URL(document.referrer);return r.origin===location.origin&&r.pathname!==location.pathname?r.href:""}catch{return""}})();
let fromRef=false;
function route(initial){
  const m=RE.exec(location.hash);
  if(!m){if(dlg?.open){pushed=false;dlg.close()}return}
  const n=+m[1];if(n<1||n>114)return;
  if(!initial&&!dlg?.open)pushed=true;
  if(initial&&backTo)fromRef=true;
  openSurah(n,m[2]?+m[2]:0).then(()=>{const x=$('[data-a="close"]',dlg);if(x){x.setAttribute("aria-label",fromRef?"Tutup & kembali ke artikel":"Tutup pembaca");x.title=fromRef?"Kembali ke artikel":"Tutup"}});
}
function closeReader(){
  if(pushed&&RE.test(location.hash))return history.back();
  if(fromRef){fromRef=false;stopAudio();if(history.length>1)history.back();else location.href=backTo;return}
  dlg.close();
}
function onClose(){
  stopAudio();document.title=prevTitle;
  if(RE.test(location.hash))history.replaceState(null,"",location.pathname+location.search);
  pushed=false;fromRef=false;
}
addEventListener("hashchange",()=>route(false));
/* home page: surah links are real URLs (/surah-<slug>/) for crawlers and new tabs; a plain tap opens the reader instead */
document.addEventListener("click",e=>{
  const a=cards.length&&e.target.closest("#grid a.m,a[data-r]");
  if(!a||e.defaultPrevented||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
  e.preventDefault();location.hash="surah-"+(a.dataset.r||a.closest("[data-n]").dataset.n);
});
/* every other page: "Dengar" buttons open the reader, 🔗 copies the link of that ayah */
document.addEventListener("click",e=>{
  const d=e.target.closest("[data-dengar]");
  if(d){const[s,a]=d.dataset.dengar.split(":");location.href=`/#surah-${s}${a?"-ayat-"+a:""}`;return}
  const c=e.target.closest(".cpa");
  if(c)copy(baseUrl()+"#"+c.closest("[id]").id,"Pautan ayat disalin ✓");
});
/* quick-jump pills: mark the section in view and keep its pill visible */
const qj=$(".qj");
if(qj&&"IntersectionObserver" in window){
  const pills=new Map($$("a",qj).map(a=>[document.getElementById(a.hash.slice(1)),a]).filter(x=>x[0])),seen=new Set();let on=null;
  const io=new IntersectionObserver(es=>{
    for(const x of es)seen[x.isIntersecting?"add":"delete"](x.target);
    const hit=[...pills].filter(x=>seen.has(x[0])).pop()?.[1];if(!hit||hit===on)return;
    on?.removeAttribute("aria-current");(on=hit).setAttribute("aria-current","true");
    const u=$("ul",qj);u.scrollTo({left:hit.offsetLeft-(u.clientWidth-hit.offsetWidth)/2,behavior:reduced?"auto":"smooth"});
  },{rootMargin:"-130px 0px -65% 0px"});
  pills.forEach((_,s)=>io.observe(s));
}
document.addEventListener("click",e=>{const r=e.target.closest("[data-retry]");if(r){e.preventDefault();route(false)}});

/* ---------- resume ---------- */
function showResume(){
  const el=$("#resume"),l=store.get("last",null);
  if(!el||!l||!info(l.s))return;
  el.innerHTML=`📌 Sambung bacaan: <a href="#surah-${l.s}-ayat-${l.a}">${esc(info(l.s).name)} ayat ${l.a}</a>`;
}
showResume();
applyFilter();

/* ---------- share bar ---------- */
if(navigator.share)$$('[data-share="native"]').forEach(b=>b.hidden=false);
document.addEventListener("click",e=>{
  const b=e.target.closest("button[data-share]");if(!b)return;
  if(b.dataset.share==="copy")return copy(b.dataset.url,"Pautan disalin ✓");
  navigator.share({title:document.title,text:b.dataset.title,url:b.dataset.url}).catch(()=>{});
});

/* ---------- ads: /iklan.js (shared with www.ilmualam.com) loads them after the first interaction or 4 s ---------- */
if($(".ad")){const s=document.createElement("script");s.src="/iklan.js";s.async=true;document.head.appendChild(s)}

/* ---------- PWA: offline cache + install button ---------- */
if("serviceWorker" in navigator&&isSecureContext)addEventListener("load",()=>navigator.serviceWorker.register("/sw.js").catch(()=>{}));
let deferred=null;const inst=$("#inst");
addEventListener("beforeinstallprompt",e=>{e.preventDefault();deferred=e;if(inst)inst.hidden=false});
inst?.addEventListener("click",async()=>{if(!deferred)return;deferred.prompt();try{await deferred.userChoice}catch{}deferred=null;inst.hidden=true});
addEventListener("appinstalled",()=>{deferred=null;if(inst)inst.hidden=true;toast("Al-Quran Online dipasang ✓")});
/* ---------- site search (header): pages + 114 surah from /assets/data/cari.json, loaded on first open ---------- */
if(!HTMLElement.prototype.showPopover)$$("[popovertarget=menu]").forEach(b=>b.addEventListener("click",()=>{location.href="/alat/"}));
const srm=$("#srm"),srb=$("#srb");
if(srm&&srb&&srm.showPopover){
  const q=$("#srq"),list=$("#srr"),hint=$("#srx"),nk=s=>String(s).toLowerCase().replace(/[\-'’`‘.,:()]/g," ").replace(/\s+/g," ").trim();
  let idx=null,sel=0,items=[];
  const load=()=>idx||(idx=fetch("/assets/data/cari.json").then(r=>r.ok?r.json():[]).catch(()=>[]));
  const open=()=>{load();if(!srm.matches(":popover-open"))srm.showPopover();q.focus();q.select()};
  srb.addEventListener("click",e=>{e.preventDefault();open()});
  addEventListener("keydown",e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="k"){e.preventDefault();open()}});
  srm.addEventListener("toggle",e=>{if(e.newState==="open"){load();q.focus()}});
  const score=(r,t,toks)=>{const tl=nk(r[0]);let s=0;for(const k of toks){if(!r[3].includes(k)&&!tl.includes(k))return -1;s+=tl.startsWith(k)||tl.includes(" "+k)?3:tl.includes(k)?2:1}const su=r[1].startsWith("/surah-");return s+(su&&tl.includes(`(${t})`)?20:su?2:0)};
  async function run(){
    const t=nk(q.value);if(!t){list.innerHTML="";items=[];hint.hidden=false;return}
    const data=await load(),toks=t.split(" ");
    const hits=data.map(r=>[score(r,t,toks),r]).filter(x=>x[0]>=0).sort((a,b)=>b[0]-a[0]).slice(0,10).map(x=>x[1]);
    const ex=encodeURIComponent(q.value.trim());
    items=[...hits.map(r=>[r[0],r[1],r[2],""]),["Cari “"+q.value.trim()+"” dalam terjemahan 6,236 ayat","/cari-ayat-al-quran/#q="+ex,"Carian kata kunci dalam terjemahan Bahasa Melayu","alt"],["Cari “"+q.value.trim()+"” di ilmualam.com ↗","https://www.ilmualam.com/search?q="+ex,"Artikel surah, doa, hukum dan panduan ibadah","alt"]];
    sel=0;hint.hidden=true;paint();
  }
  function paint(){list.innerHTML=items.map((r,i)=>`<li${r[3]?' class="alt"':""}><a href="${esc(r[1])}" role="option" aria-selected="${i===sel}"><strong>${esc(r[0])}</strong><small>${esc(r[2])}</small></a></li>`).join("")}
  q.addEventListener("input",run);
  q.addEventListener("keydown",e=>{
    if(e.key==="ArrowDown"||e.key==="ArrowUp"){e.preventDefault();if(!items.length)return;sel=(sel+(e.key==="ArrowDown"?1:items.length-1))%items.length;paint();$$("a",list)[sel]?.scrollIntoView({block:"nearest"})}
    else if(e.key==="Enter"&&items[sel]){e.preventDefault();location.href=items[sel][1];srm.hidePopover()}
  });
  list.addEventListener("click",e=>{if(e.target.closest("a"))srm.hidePopover()});
}
if(RE.test(location.hash))route(true);
})();
