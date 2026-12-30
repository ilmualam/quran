/*! IlmuAlam Pusat Belajar | progress of the 4 steps on /belajar/ (markup: tools/pages23.py) */
(()=>{"use strict";
const list=document.getElementById("blg");if(!list)return;
const get=(k,d)=>{try{return JSON.parse(localStorage.getItem("ilmq:"+k))??d}catch{return d}};
const set=(k,v)=>{try{localStorage.setItem("ilmq:"+k,JSON.stringify(v))}catch{}};
const items=[...list.children];

// mengaji and iqra' are ticked inside those tools; tajwid and solat on this page
const count=k=>k==="mengaji"?Object.keys(get("mengaji",{})).length:k==="iqra"?(get("iqra",{}).d||[]).length:get("belajar",{})[k]?1:0;

function paint(){
  let next=null;
  for(const li of items){
    const max=+li.dataset.max,n=Math.min(count(li.dataset.step),max),done=n>=max,b=li.querySelector("[data-done]");
    li.querySelector("progress").value=n;
    li.querySelector(".blt").textContent=done?"✓ Selesai":n?`${n} / ${max} selesai`:"Belum bermula";
    if(b){b.setAttribute("aria-pressed",String(done));b.textContent=done?"✓ Selesai":"Tanda selesai"}
    if(!done&&!next)next=li;
    li.classList.remove("now");
  }
  const started=items.some(li=>count(li.dataset.step));
  if(next&&started)next.classList.add("now");
  document.getElementById("bln").textContent=!started?"Kemajuan disimpan dalam pelayar ini sahaja."
    :next?`Langkah seterusnya: ${next.querySelector(".tn").firstChild.textContent.trim()}.`:"Alhamdulillah, semua langkah selesai. Teruskan dengan jadual khatam.";
}
list.addEventListener("click",e=>{
  const b=e.target.closest("[data-done]");if(!b)return;
  const s=get("belajar",{}),k=b.dataset.done;s[k]?delete s[k]:s[k]=1;set("belajar",s);paint();
});
addEventListener("pageshow",paint);
paint();
})();
