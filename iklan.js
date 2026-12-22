/*! Ilmu Alam ads v2 | www.ilmualam.com + quran.ilmualam.com
   Sends the ad request each unit is missing, adds middle ads between sections, loads every ad shortly before it is
   seen, and closes the space of units Google left empty. Google's own ad code is not changed. */
(()=>{"use strict";
if(window.ilmuAds)return;window.ilmuAds=1;
const CLIENT="ca-pub-0182550701431501",QURAN=!!document.querySelector('script[src*="quran-home.js"]');
// gap = least distance in pixels between two ads; start = no middle ad before this point; max = most middle ads added
const C=QURAN?{slot:"3127379609",at:".ct>section",box:".ct",skip:"#bacaan,#surah,#kira",gap:1900,start:1900,max:3}
  :{slot:"8768070165",at:"body.is-post .post-body h2",box:".post-body",gap:1600,start:1300,max:4,fluid:true,
    skip:"[class*=hero] *,table *,details *,nav *,li *,aside *,blockquote *,[class*=card] *,[class*=toc] *"};
const $$=(s,r=document)=>[...r.querySelectorAll(s)],Y=e=>e.getBoundingClientRect().top+scrollY;
const css=document.createElement("style");
// .ad.ad: the Quran site's own boxes keep their full height until they are off screen, instead of closing at once
css.textContent=".ad.ad{min-height:314px}.ad.ad:has(ins[data-ad-status=unfilled]){display:block}.iklan-mid{margin:28px 0;min-height:306px;text-align:center;clear:both}.iklan-mid>span{display:block;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;opacity:.65;margin:0 0 6px}.iklan-tutup{display:none!important}";
document.head.appendChild(css);

/* the theme loads Google's library on www; the Quran site waits for the first interaction or 4 s so ads never delay first paint */
let lib=!!document.querySelector('script[src*="adsbygoogle.js"]');
const loadLib=()=>{
  if(lib)return;lib=true;
  const s=document.createElement("script");s.async=true;s.crossOrigin="anonymous";
  s.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client="+CLIENT;document.head.appendChild(s);
};

/* push() fills the first waiting unit in the page, so units further away are hidden from it (class removed) until they are near */
const push=()=>{try{(window.adsbygoogle=window.adsbygoogle||[]).push({})}catch{}};
const near=new IntersectionObserver(es=>es.forEach(({isIntersecting,target:t})=>{
  if(!isIntersecting)return;
  near.unobserve(t);
  if(!t.matches(".iklan-mid")){t.classList.add("adsbygoogle");push();return}
  const i=document.createElement("ins");i.className="adsbygoogle";i.style.cssText="display:block;text-align:center";
  i.dataset.adClient=CLIENT;i.dataset.adSlot=C.slot;
  if(C.fluid){i.dataset.adLayout="in-article";i.dataset.adFormat="fluid"}
  else{i.dataset.adFormat="auto";i.dataset.fullWidthResponsive="true"}
  t.appendChild(i);watch(i);push();
}),{rootMargin:"900px 0px"});

/* empty units: close the space only while it is off screen, so the text never jumps under the reader's eyes */
const BOX=".iklan-mid,.ad,.before-ads,.after-ads,.google-auto-placed,.sidebar .widget";
const anchors=window.CSS&&CSS.supports("overflow-anchor","auto"); // without this (older Safari) only close boxes below the reader
const gone=new IntersectionObserver(es=>es.forEach(({isIntersecting,boundingClientRect:r,target:t})=>{
  if(!isIntersecting&&(anchors||r.top>0)){t.classList.add("iklan-tutup");gone.unobserve(t)}
}),{rootMargin:"60px 0px"});
const seen=new WeakSet();
const empty=i=>{if(i.dataset.adStatus==="unfilled"&&!seen.has(i)){seen.add(i);gone.observe(i.closest(BOX)||i)}};
function watch(i){empty(i);new MutationObserver(()=>empty(i)).observe(i,{attributes:true,attributeFilter:["data-ad-status"]})}

const sulvoTag=document.querySelector('head script[src*="live.demand.supply/up.js"]');
function middle(units){
  const spots=$$(C.at).filter(h=>!h.matches(C.skip)&&h.offsetParent);
  if(!spots.length)return;
  const box=spots[0].closest(C.box),top=Y(box),end=top+box.offsetHeight,taken=units.concat($$(".demand-supply")).filter(i=>i.offsetParent).map(Y),plan=[];
  for(const h of spots){
    const y=Y(h);
    if(plan.length>=C.max||y-top<C.start||end-y<900||y<scrollY+innerHeight+200||taken.some(t=>Math.abs(t-y)<C.gap))continue;
    taken.push(y);plan.push(h);
  }
  plan.forEach((h,k)=>{
    const a=document.createElement("aside");
    a.className="iklan-mid";a.setAttribute("aria-label","Iklan");a.innerHTML="<span>Iklan</span>";
    h.before(a);
    if(QURAN||k||!sulvoTag)return near.observe(a);
    // www: Sulvo takes the first middle ad, plus the sticky ad at the bottom of phones (the Quran site has both in its HTML)
    a.insertAdjacentHTML("beforeend",'<div data-ad="ilmualam.com_fluid_all_middle_post" data-devices="m:1,t:1,d:1"  style="min-height: 616px;" class="demand-supply"></div>');
    document.body.insertAdjacentHTML("afterbegin",'<div data-ad="ilmualam.com_sticky_mobile_bottom_1" data-devices="m:1,t:1,d:0"   class="demand-supply"></div>');
    // Sulvo's documented call for units added after its script has run; if it has not run yet, it finds them by itself
    const s=window.demandSupply&&window.demandSupply.surge;
    if(s&&s.displayAd)["fluid_all_middle_post","sticky_mobile_bottom_1"].forEach(n=>{try{s.displayAd("ilmualam.com_"+n)}catch{}});
  });
}

function start(){
  const units=$$("ins.adsbygoogle").filter(i=>i.dataset.adSlot);
  middle(units);
  /* Requests still queued (library not loaded yet) go to the first waiting units; every other waiting unit needs its own.
     On www the theme adds the article units late, so either they or the sidebar units stayed blank, whichever lost the race. */
  let queued=Array.isArray(window.adsbygoogle)?window.adsbygoogle.length:0;
  units.forEach(i=>{
    watch(i);
    if(i.dataset.adsbygoogleStatus||queued-->0)return;
    i.classList.remove("adsbygoogle");near.observe(i);
  });
  $$(".google-auto-placed ins").forEach(watch);
  new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{
    if(n.nodeType===1&&n.matches(".google-auto-placed"))$$("ins",n).forEach(watch);
  }))).observe(document.body,{childList:true,subtree:true});
}
const EV=["scroll","pointerdown","keydown","touchstart"];
let on=false;
const go=()=>{
  if(on)return;
  on=true;EV.forEach(t=>removeEventListener(t,go));
  if(QURAN&&!document.querySelector(".ad"))return; // a page without ads stays without ads
  loadLib();start();
};
const wait=QURAN?4000:300,later=()=>setTimeout(go,wait);
if(QURAN)EV.forEach(t=>addEventListener(t,go,{passive:true}));
if(document.readyState==="complete")later();else addEventListener("load",later);
})();
