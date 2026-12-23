/*! Ilmu Alam ads v3 | www.ilmualam.com + quran.ilmualam.com
   Sends the ad request each unit is missing, adds middle ads between sections, loads every ad shortly before it is
   seen, monitors both AdSense and Sulvo slots, backfills empty www Sulvo middle ads with AdSense, and closes empty space. */
(()=>{"use strict";
if(window.ilmuAds)return;window.ilmuAds=1;

const CLIENT="ca-pub-0182550701431501";
const QURAN=!!document.querySelector('script[src*="quran-home.js"]');
// gap = least distance in pixels between two ads; start = no middle ad before this point; max = most middle ads added
const C=QURAN
  ?{slot:"3127379609",at:".ct>section",box:".ct",skip:"#bacaan,#surah,#kira",gap:1900,start:1900,max:3}
  :{slot:"8768070165",at:"body.is-post .post-body h2",box:".post-body",gap:1600,start:1300,max:4,fluid:true,
    skip:"[class*=hero] *,table *,details *,nav *,li *,aside *,blockquote *,[class*=card] *,[class*=toc] *"};

const COLLAPSE_NOW=true;   // true = remove blank space immediately; false = collapse only when off screen (strict CLS)
const BACKFILL=true;       // true = swap empty www Sulvo middle ad to AdSense once
const SULVO_TIMEOUT=4000;  // ms to wait for Sulvo auction after nearing viewport
const AD_TIMEOUT=6000;     // ms to wait for AdSense response after nearing viewport

const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const Y=e=>e.getBoundingClientRect().top+scrollY;

/* Inject stylesheet with matching min-height and clean collapse rules */
const css=document.createElement("style");
css.textContent=
  ".ad.ad{min-height:250px}"+
  (COLLAPSE_NOW
    ?".ad.ad:has(ins[data-ad-status=unfilled]),.iklan-mid:has(ins[data-ad-status=unfilled]),.google-auto-placed:has(ins[data-ad-status=unfilled]){display:none!important;min-height:0!important;margin:0!important;padding:0!important}"
    :".ad.ad:has(ins[data-ad-status=unfilled]){display:block}")+
  ".iklan-mid{margin:28px 0;min-height:250px;text-align:center;clear:both}"+
  ".iklan-mid>span{display:block;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;opacity:.65;margin:0 0 6px}"+
  ".iklan-tutup{display:none!important;min-height:0!important;margin:0!important;padding:0!important}";
document.head.appendChild(css);

/* the theme loads Google's library on www; the Quran site waits for the first interaction or 4 s so ads never delay first paint */
let lib=!!document.querySelector('script[src*="adsbygoogle.js"]');
const loadLib=()=>{
  if(lib)return;lib=true;
  const s=document.createElement("script");
  s.async=true;s.crossOrigin="anonymous";
  s.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client="+CLIENT;
  document.head.appendChild(s);
};

/* push() fills the first waiting unit in the page, so units further away are hidden from it (class removed) until they are near */
const push=()=>{try{(window.adsbygoogle=window.adsbygoogle||[]).push({})}catch{}};

const BOX=".iklan-mid,.ad,.before-ads,.after-ads,.google-auto-placed,.sidebar .widget";
const anchors=window.CSS&&CSS.supports("overflow-anchor","auto"); // without this (older Safari) only close boxes below the reader
const seen=new WeakSet();
const adWatched=new WeakSet();
const sulvoWatched=new WeakSet();

const gone=new IntersectionObserver(es=>es.forEach(({isIntersecting,boundingClientRect:r,target:t})=>{
  if(!isIntersecting&&(anchors||r.top>0)){
    t.style.setProperty("min-height","0","important");
    t.classList.add("iklan-tutup");
    gone.unobserve(t);
  }
}),{rootMargin:"60px 0px"});

const closeBox=el=>{
  const box=el.closest(BOX)||el;
  if(COLLAPSE_NOW){
    box.style.setProperty("min-height","0","important");
    box.classList.add("iklan-tutup");
  }else{
    gone.observe(box);
  }
};

const empty=i=>{
  if(i.dataset.adStatus==="unfilled"&&!seen.has(i)){
    seen.add(i);
    closeBox(i);
  }
};

/* Catches AdSense units blocked by ad blockers or stuck with no response after coming near viewport */
const adFallbackObs=new IntersectionObserver(es=>es.forEach(({isIntersecting,target:i})=>{
  if(!isIntersecting)return;
  adFallbackObs.unobserve(i);
  setTimeout(()=>{
    if(!i.isConnected||seen.has(i)||!i.classList.contains("adsbygoogle"))return;
    if(i.dataset.adStatus==="filled")return;
    if(i.dataset.adStatus==="unfilled"||!i.querySelector("iframe")){
      seen.add(i);
      closeBox(i);
    }
  },AD_TIMEOUT);
}),{rootMargin:"400px 0px"});

function watch(i){
  if(seen.has(i))return;
  empty(i);
  if(seen.has(i)||adWatched.has(i))return;
  adWatched.add(i);
  new MutationObserver(()=>empty(i)).observe(i,{attributes:true,attributeFilter:["data-ad-status"]});
  adFallbackObs.observe(i);
}

const near=new IntersectionObserver(es=>es.forEach(({isIntersecting,target:t})=>{
  if(!isIntersecting)return;
  near.unobserve(t);
  if(!t.matches(".iklan-mid")){
    t.classList.add("adsbygoogle");
    watch(t);
    push();
    return;
  }
  const i=document.createElement("ins");
  i.className="adsbygoogle";
  i.style.cssText="display:block;text-align:center";
  i.dataset.adClient=CLIENT;
  i.dataset.adSlot=C.slot;
  if(C.fluid){i.dataset.adLayout="in-article";i.dataset.adFormat="fluid"}
  else{i.dataset.adFormat="auto";i.dataset.fullWidthResponsive="true"}
  t.appendChild(i);
  watch(i);
  push();
}),{rootMargin:"900px 0px"});

const isVisible=el=>{
  const cs=getComputedStyle(el);
  return cs.display!=="none"&&cs.visibility!=="hidden"&&parseFloat(cs.opacity)!==0;
};

const isSulvoFilled=ds=>{
  const roots=ds.shadowRoot?[ds,ds.shadowRoot]:[ds];
  return roots.some(root=>{
    const media=[...root.querySelectorAll("iframe,img,ins,video,canvas,object,embed")].some(n=>{
      if(!isVisible(n))return false;
      const r=n.getBoundingClientRect();
      return r.width>10&&r.height>20;
    });
    if(media)return true;
    return [...root.children].some(c=>{
      if(!isVisible(c))return false;
      const r=c.getBoundingClientRect();
      if(r.height<=20)return false;
      const txt=(c.innerText||c.textContent||"")
        .replace(/\b(iklan|advertisement|ads?|sponsored)\b/gi,"")
        .trim();
      return txt.length>5;
    });
  });
};

const sulvoObs=new IntersectionObserver(es=>es.forEach(e=>{
  if(!e.isIntersecting)return;
  const ds=e.target;
  sulvoObs.unobserve(ds);
  setTimeout(()=>{
    if(!ds.isConnected||isSulvoFilled(ds))return;
    ds.style.removeProperty("min-height");
    const box=ds.closest(BOX);
    if(BACKFILL&&!QURAN&&box&&box.matches(".iklan-mid")&&!box.dataset.backfilled){
      box.dataset.backfilled="1";
      ds.remove();
      near.observe(box);
      return;
    }
    closeBox(ds);
  },SULVO_TIMEOUT);
}),{rootMargin:"400px 0px"});

const watchSulvo=ds=>{
  if(sulvoWatched.has(ds))return;
  sulvoWatched.add(ds);
  if(ds.dataset.ad&&ds.dataset.ad.includes("sticky_mobile")&&innerWidth>=1024){
    ds.style.setProperty("min-height","0","important");
    ds.classList.add("iklan-tutup");
    return;
  }
  sulvoObs.observe(ds);
};

const sulvoTag=document.querySelector('script[src*="live.demand.supply/up.js"]');
function middle(units){
  const spots=$$(C.at).filter(h=>!h.matches(C.skip)&&h.offsetParent);
  if(!spots.length)return;
  const box=spots[0].closest(C.box);
  if(!box)return;
  const top=Y(box),end=top+box.offsetHeight,taken=units.concat($$(".demand-supply")).filter(i=>i.offsetParent).map(Y),plan=[];
  for(const h of spots){
    const y=Y(h);
    if(plan.length>=C.max||y-top<C.start||end-y<900||y<scrollY+innerHeight+200||taken.some(t=>Math.abs(t-y)<C.gap))continue;
    taken.push(y);plan.push(h);
  }
  plan.forEach((h,k)=>{
    const a=document.createElement("aside");
    a.className="iklan-mid";a.setAttribute("aria-label","Iklan");a.innerHTML="<span>Iklan</span>";
    h.before(a);
    if(QURAN||k||!sulvoTag){near.observe(a);return}
    // www: Sulvo takes the first middle ad, plus the sticky ad at the bottom of phones (the Quran site has both in its HTML)
    a.insertAdjacentHTML("beforeend",'<div data-ad="ilmualam.com_fluid_all_middle_post" data-devices="m:1,t:1,d:1" style="min-height:250px;" class="demand-supply"></div>');
    const added=["fluid_all_middle_post"];
    if(innerWidth<1024&&!document.querySelector('[data-ad="ilmualam.com_sticky_mobile_bottom_1"]')){
      document.body.insertAdjacentHTML("afterbegin",'<div data-ad="ilmualam.com_sticky_mobile_bottom_1" data-devices="m:1,t:1,d:0" class="demand-supply"></div>');
      added.push("sticky_mobile_bottom_1");
    }
    const s=window.demandSupply&&window.demandSupply.surge;
    if(s&&s.displayAd)added.forEach(n=>{try{s.displayAd("ilmualam.com_"+n)}catch{}});
  });
}

function start(){
  const units=$$("ins.adsbygoogle").filter(i=>i.dataset.adSlot);
  middle(units);
  let queued=Array.isArray(window.adsbygoogle)?window.adsbygoogle.length:0;
  units.forEach(i=>{
    if(i.dataset.adsbygoogleStatus||queued-->0){watch(i);return}
    i.classList.remove("adsbygoogle");
    near.observe(i);
  });
  $$(".google-auto-placed ins").forEach(watch);
  $$(".demand-supply").forEach(watchSulvo);
  new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{
    if(n.nodeType!==1)return;
    if(n.matches(".google-auto-placed"))$$("ins",n).forEach(watch);
    else $$(".google-auto-placed ins",n).forEach(watch);
    if(n.matches(".demand-supply"))watchSulvo(n);
    $$(".demand-supply",n).forEach(watchSulvo);
  }))).observe(document.body,{childList:true,subtree:true});
}

const EV=["scroll","pointerdown","keydown","touchstart"];
let on=false;
const go=()=>{
  if(on)return;
  on=true;
  EV.forEach(t=>removeEventListener(t,go));
  if(QURAN&&!document.querySelector(".ad")){
    $$(".demand-supply").forEach(watchSulvo);
    return;
  }
  loadLib();
  start();
};
const wait=QURAN?4000:300,later=()=>setTimeout(go,wait);
if(QURAN)EV.forEach(t=>addEventListener(t,go,{passive:true}));
if(document.readyState==="complete")later();else addEventListener("load",later);
})();
