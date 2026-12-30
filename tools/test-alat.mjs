/* Browser tests for the tool pages: JS output must equal the build-time HTML (tools/plans.py), plus tasbih, search and reader links. */
import { createRequire } from 'module';
const require = createRequire(process.env.PLAYWRIGHT_PATH||'/opt/node-tools/node_modules/');
const TOOLS=new URL('.',import.meta.url).pathname;
const { chromium } = require('playwright');
// usage: node tools/test-alat.mjs            builds a temp copy of the working tree for TEST_DAY and tests that
//        node tools/test-alat.mjs <base-url> tests a site you serve yourself; it must be built with SOLAT_DATE=2026-10-18
// The clock below is frozen at TEST_DAY and every "JS == build" check compares with HTML built for that day, while CI and
// the daily refresh commit pages built for today (SOLAT_DATE), so testing the committed pages directly fails by design.
import { execSync as sh, spawn } from 'child_process';
import { mkdtempSync, rmSync } from 'fs';
import { tmpdir } from 'os';
const TEST_DAY='2026-10-18';
let B=process.argv[2],SITE=null,SRV=null;
if(!B){
  SITE=mkdtempSync(tmpdir()+'/alat-site-');
  const repo=new URL('..',import.meta.url).pathname;
  sh(`tar -C '${repo}' --exclude=./.git --exclude=./node_modules -cf - . | tar -C '${SITE}' -xf -`);
  sh('python3 tools/build.py',{cwd:SITE,stdio:'ignore',env:{...process.env,SOLAT_DATE:TEST_DAY}});
  const port=8800+Math.floor(Math.random()*900);
  SRV=spawn('python3',['-m','http.server',String(port),'-b','127.0.0.1','-d',SITE],{stdio:'ignore'});SRV.unref();  // lets node exit when the tests end; the exit hook stops it
  B=`http://127.0.0.1:${port}/`;
  for(let i=0;;i++){try{await fetch(B);break}catch(e){if(i>100)throw e;await new Promise(r=>setTimeout(r,100))}}
  const done=()=>{SRV.kill();rmSync(SITE,{recursive:true,force:true})};
  process.on('exit',done);process.on('SIGINT',()=>process.exit(130));
}
const browser=await chromium.launch();
const ctx=await browser.newContext({viewport:{width:390,height:844}});
await ctx.route('https://www.e-solat.gov.my/**',r=>r.fulfill({status:200,contentType:'application/json',body:'{}'}));
const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)process.exitCode=1};
// Logged by Google's own ad iframe, on some runs only: a report-only notice that blocks nothing. Every other console error still fails.
const AD_NOTICE=/^Framing 'https:\/\/www\.google\.com\/' violates the following report-only Content Security Policy directive/;
async function open(p){const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));pg.on('console',m=>{if(m.type()==='error'&&!AD_NOTICE.test(m.text()))errs.push(m.text())});await pg.clock.setFixedTime(new Date(TEST_DAY+'T10:00:00'));await pg.goto(B+p,{waitUntil:'networkidle'});pg.errs=errs;return pg}
// raw pre-rendered html
const rawCtx=await browser.newContext({javaScriptEnabled:false});
const raw=async(p,sel)=>{const pg=await rawCtx.newPage();await pg.goto(B+p);const h=await pg.$eval(sel,e=>e.innerHTML);await pg.close();return h};

// khatam
let pg=await open('jadual-khatam-al-quran/');
ok(await raw('jadual-khatam-al-quran/','#kt tbody')===await pg.$eval('#kt tbody',e=>e.innerHTML),'khatam tbody JS == build');
ok(await raw('jadual-khatam-al-quran/','#ksum')===await pg.$eval('#ksum',e=>e.innerHTML),'khatam summary JS == build');
// compare JS vs python for other combos
const {execSync}=await import('child_process');
for(const [D,r] of [[29,0],[7,0],[15,0],[365,0],[30,100],[3,600],[1,0]]){
  await pg.fill('#kd',String(D));await pg.fill('#kr',String(r));await pg.dispatchEvent('#kf','input');
  const js=await pg.$eval('#ksum',e=>e.innerHTML)+await pg.$eval('#kt tbody',e=>e.innerHTML);
  const py=execSync(`cd ${TOOLS} && python3 -c "import plans as P,datetime as d;s,t=P.khatam_html(${D},${r},d.date(2026,10,18));print(s+t,end='')"`).toString();
  ok(js===py,`khatam D=${D} r=${r} JS==py (${(await pg.$$('#kt tbody tr')).length} rows)`);
}
ok(pg.url().includes('#hari=1'),'hash updated '+pg.url());
await pg.fill('#kd','30');await pg.fill('#kr','0');await pg.dispatchEvent('#kf','input');
await pg.check('#kt input[data-d="1"]');await pg.check('#kt input[data-d="2"]');
ok((await pg.textContent('#kprog')).includes('2 daripada 30'),'progress text');
await pg.reload({waitUntil:'networkidle'});
ok(await pg.isChecked('#kt input[data-d="2"]'),'progress persisted');
const [dl]=await Promise.all([pg.waitForEvent('download'),pg.click('[data-act=ics]')]);
const fs=await import('fs');globalThis.fs=fs;const p2=await dl.path();const ics=fs.readFileSync(p2,'utf8');
ok(ics.startsWith('BEGIN:VCALENDAR')&&(ics.match(/BEGIN:VEVENT/g)||[]).length===30,'ics 30 events '+dl.suggestedFilename());
ok(pg.errs.length===0,'khatam no errors '+pg.errs);

// hafazan
pg=await open('jadual-hafazan-al-quran/');
ok(await raw('jadual-hafazan-al-quran/','#ht tbody')===await pg.$eval('#ht tbody',e=>e.innerHTML),'hafazan tbody JS == build');
ok(await raw('jadual-hafazan-al-quran/','#hsum')===await pg.$eval('#hsum',e=>e.innerHTML),'hafazan summary JS == build');
for(const [k,o,u,n,w] of [['all','mushaf','page',1,'6j'],['s36','mushaf','ayat',3,'5s'],['j29','pendek','ayat',7,'5j'],['j1','mushaf','page',2,'7'],['all','pendek','ayat',2,'7']]){
  await pg.selectOption('#htg',k);await pg.selectOption('#hu',u);if(u==='ayat')await pg.selectOption('#ho',o);await pg.fill('#hn',String(n));await pg.selectOption('#hw',w);
  const js=await pg.$eval('#hsum',e=>e.innerHTML)+await pg.$eval('#ht tbody',e=>e.innerHTML);
  const py=execSync(`cd ${TOOLS} && python3 -c "import plans as P,datetime as d;s,t=P.hafazan_html('${k}','${o}','${u}',${n},'${w}',d.date(2026,10,18));print(s+t,end='')"`).toString();
  ok(js===py,`hafazan ${k} ${o} ${u} ${n} ${w} JS==py`);
}
ok(pg.errs.length===0,'hafazan no errors '+pg.errs);

// tasbih
pg=await open('tasbih-digital/');
for(let i=0;i<33;i++)await pg.click('#tbtn');
ok((await pg.textContent('#trm'))==='Alhamdulillah'&&(await pg.textContent('#tcnt'))==='0','tasbih advances after 33');
await pg.click('#tbtn');await pg.click('#tundo');
ok((await pg.textContent('#tday'))==='33','tasbih day total after undo');
await pg.click('#tpre button[data-p=bebas]');await pg.fill('#tn','5');for(let i=0;i<5;i++)await pg.click('#tbtn');
ok((await pg.textContent('#tcnt'))==='5'&&(await pg.textContent('#ttgt'))==='/ 5','tasbih custom target');
await pg.reload({waitUntil:'networkidle'});
ok((await pg.textContent('#tcnt'))==='5','tasbih persisted');
ok(pg.errs.length===0,'tasbih no errors '+pg.errs);

// cari
pg=await open('cari-ayat-al-quran/');
await pg.fill('#cq','sabar');await pg.waitForFunction(()=>document.querySelectorAll('#cres li').length>0);
ok(/Ditemui \d+ ayat/.test(await pg.textContent('#cstat')),'search sabar: '+await pg.textContent('#cstat'));
await pg.fill('#cq','2:255');await pg.waitForFunction(()=>document.querySelector('#cstat').textContent.includes('255'));
ok((await pg.textContent('#cres')).includes('Al-Baqarah 2:255'),'search ref 2:255');
await pg.fill('#cq','ibu bapa');await pg.waitForTimeout(500);
ok(/Ditemui/.test(await pg.textContent('#cstat')),'search multi-word: '+await pg.textContent('#cstat'));
await pg.fill('#cq','xyzqq');await pg.waitForTimeout(500);ok((await pg.textContent('#cstat')).startsWith('Tiada'),'no result msg');
ok(pg.errs.length===0,'cari no errors '+pg.errs);

// waktu solat: build == JS for KL today, and JS == Python for other cities/dates
pg=await open('waktu-solat/');
ok(await raw('waktu-solat/','#stimes')===await pg.$eval('#stimes',e=>{const c=e.cloneNode(true);c.querySelectorAll('.nx').forEach(x=>x.removeAttribute('class'));return c.innerHTML}),'solat times JS == build');
ok(await raw('waktu-solat/','#smon tbody')===await pg.$eval('#smon tbody',e=>e.innerHTML),'solat month JS == build');
ok(/lagi|esok/.test(await pg.textContent('#snext')),'solat countdown: '+await pg.textContent('#snext'));
for(const slug of ['kota-kinabalu','kangar','johor-bahru','kuching','gua-musang']){
  await pg.selectOption('#sc',slug);await pg.waitForFunction(s=>document.querySelector('#sdate').textContent.length>0&&location.hash.includes(s),slug);
  await pg.waitForTimeout(150);
  const official=!(await pg.textContent('#ssrc')).includes('kiraan anggaran');
  if(official){ok(true,`solat ${slug}: official data shown`);continue}
  const js=await pg.$$eval('#smon tbody tr',rs=>rs.map(r=>[...r.cells].slice(1).map(c=>c.textContent).join(' ')));
  const py=execSync(`cd ${TOOLS} && python3 -c "import solat as S;c=[c for c in S.CITIES if c[0]=='${slug}'][0];print('\\n'.join(' '.join(S.hm(x) for x in S.solat_day(2026,10,d,c[3],c[4])) for d in range(1,32)))"`).toString().trim().split('\n');
  ok(JSON.stringify(js)===JSON.stringify(py),`solat ${slug} October JS == Python`);
}
ok(pg.errs.length===0,'solat no errors '+pg.errs);

// live e-solat layer (synced index hidden): a mocked month must replace the calculation and be labelled official
{
  const c2=await browser.newContext({viewport:{width:390,height:844}});
  const mock=execSync(`cd ${TOOLS} && python3 -c "
import json,solat as S
M=['Jan','Feb','Mac','Apr','Mei','Jun','Jul','Ogo','Sep','Okt','Nov','Dis']
f=lambda x:'%02d:%02d:00'%(x//60,x%60)
out=[]
for d in range(1,32):
  t=[x+3 for x in S.solat_day(2026,10,d,6.441,100.198)]
  out.append(dict(hijri='1448-05-%02d'%d,date='%02d-Okt-2026'%d,imsak=f(t[0]),fajr=f(t[1]),syuruk=f(t[2]),dhuhr=f(t[3]),asr=f(t[4]),maghrib=f(t[5]),isha=f(t[6])))
print(json.dumps(dict(prayerTime=out,status='OK!')))"`).toString();
  await c2.route('**/assets/data/solat/index.json',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));  // no synced file -> live layer
  await c2.route('https://www.e-solat.gov.my/**',r=>r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:mock}));
  const p2=await c2.newPage();const errs=[];p2.on('pageerror',e=>errs.push(e.message));
  await p2.clock.setFixedTime(new Date(TEST_DAY+'T10:00:00'));await p2.goto(B+'waktu-solat/#bandar=kangar',{waitUntil:'networkidle'});
  await p2.waitForFunction(()=>document.querySelector('#ssrc').textContent.includes('e-solat'));
  const want=JSON.parse(mock).prayerTime[17];
  ok((await p2.textContent('#stimes')).includes(want.fajr.slice(0,5))&&(await p2.textContent('#shij')).includes('18 Jamadilawal 1448'),'live e-solat month shown + hijri from JAKIM');
  ok(errs.length===0,'live e-solat no errors '+errs);
  await c2.close();
}

// state pages: build == JS for today, month and all-zones tables; clicking a zone switches the timetable
for(const st of ['sabah','perlis']){
  pg=await open(`waktu-solat/${st}/`);
  const strip=e=>{const c=e.cloneNode(true);c.querySelectorAll('.nx').forEach(x=>x.removeAttribute('class'));return c.innerHTML};
  ok(await raw(`waktu-solat/${st}/`,'#stimes')===await pg.$eval('#stimes',strip),`state ${st}: times JS == build`);
  ok(await raw(`waktu-solat/${st}/`,'#smon tbody')===await pg.$eval('#smon tbody',e=>e.innerHTML),`state ${st}: month JS == build`);
  ok(await raw(`waktu-solat/${st}/`,'#szt tbody')===await pg.$eval('#szt tbody',e=>e.innerHTML),`state ${st}: all-zones JS == build`);
  ok(pg.errs.length===0,`state ${st}: no errors `+pg.errs);
}
await pg.goto(B+'waktu-solat/sabah/',{waitUntil:'networkidle'});
const z2=await pg.$$eval('#szt a[data-zone]',a=>a.map(x=>x.dataset.zone)[1]);
await pg.click(`#szt a[data-zone="${z2}"]`);await pg.waitForTimeout(200);
ok((await pg.textContent('#sdate')).includes(z2)&&pg.url().includes('bandar='+z2),'state zone click switches timetable to '+z2);

// doa
pg=await open('doa-harian/');
await pg.fill('#dq','makan');await pg.waitForTimeout(100);
ok(/Menunjukkan [1-9]/.test(await pg.textContent('#dcnt')),'doa search: '+await pg.textContent('#dcnt'));
await pg.fill('#dq','');await pg.click('#dcat button[data-c=keluarga]');
ok(await pg.isVisible('#q17-24')&&!(await pg.isVisible('#bangun-tidur')),'doa category filter');
ok(await pg.$eval('#q2-201',e=>e.querySelector('.dar').textContent.split(/\s+/)[3]===e.querySelector('mark').textContent.split(/\s+/)[0]),'doa highlight starts at Rabbana (word 4 of 2:201)');
ok(pg.errs.length===0,'doa no errors '+pg.errs);

// zikir
pg=await open('zikir-pagi-petang/');
for(let i=0;i<3;i++)await pg.click('#bismillah .zc');
ok((await pg.textContent('#bismillah .zc')).includes('Selesai'),'zikir counter completes at 3');
await pg.reload({waitUntil:'networkidle'});
ok((await pg.textContent('#bismillah .zc')).includes('Selesai')&&(await pg.textContent('#pagi-petang .zprog')).startsWith('1 /'),'zikir persisted + progress');
ok(pg.errs.length===0,'zikir no errors '+pg.errs);

// tajwid
pg=await open('belajar-tajwid/');
await pg.click('#tjgrid button[data-h="ب"]');ok((await pg.textContent('#tjout')).includes('Iqlab'),'tajwid nun+ba = iqlab');
await pg.click('#tjgrid button[data-h="ع"]');ok((await pg.textContent('#tjout')).includes('Izhar Halqi'),'tajwid nun+ain = izhar');
await pg.click('#tjgrid button[data-h="ر"]');ok((await pg.textContent('#tjout')).includes('Bila Ghunnah'),'tajwid nun+ra = idgham bila ghunnah');
await pg.click('#tjgrid button[data-h="ك"]');ok((await pg.textContent('#tjout')).includes('Ikhfa'),'tajwid nun+kaf = ikhfa');
await pg.click('#tjmode button[data-m=mim]');await pg.click('#tjgrid button[data-h="م"]');ok((await pg.textContent('#tjout')).includes('Mithlain'),'tajwid mim+mim = idgham mithlain');
await pg.click('#qz [data-qstart]');
for(let i=0;i<10;i++){await pg.click('#qz button[data-a] >> nth=0');await pg.click('#qz [data-next]')}
ok(/Markah anda: \d+ \/ 10/.test(await pg.textContent('#qz')),'tajwid quiz completes: '+(await pg.textContent('.qzs')));
ok(pg.errs.length===0,'tajwid no errors '+pg.errs);

// waktu berbuka puasa: build == JS, JS == Python for another zone, tracker, .ics, official upgrade
pg=await open('waktu-berbuka-puasa/');
ok(await raw('waktu-berbuka-puasa/','#rmt tbody')===await pg.$eval('#rmt tbody',e=>e.innerHTML),'ramadan table JS == build');
ok(await raw('waktu-berbuka-puasa/','#rtd')===await pg.$eval('#rtd',e=>e.innerHTML),'ramadan today strip JS == build');
ok(await raw('waktu-berbuka-puasa/','#rph')===await pg.$eval('#rph',e=>e.innerHTML),'ramadan phase JS == build');
ok((await pg.$$('#rmt tbody tr')).length>=29,'ramadan rows '+(await pg.$$('#rmt tbody tr')).length);
ok(/Maghrib hari ini|Berbuka|Imsak/.test(await pg.textContent('#rcd')),'ramadan countdown: '+await pg.textContent('#rcd'));
{const ip=await open('waktu-imsak/selangor/');await ip.waitForTimeout(300);const c=await ip.textContent('#rcd');ok(/^⏳ Imsak esok \d\d:\d\d · lagi \d+j \d\dm \d\ds$/.test(c),'imsak countdown targets imsak: '+c);ok(!ip.errs.length,'imsak no errors '+ip.errs.join(' | '));await ip.close();}
await pg.selectOption('#rz','SBH07');await pg.waitForFunction(()=>location.hash.includes('SBH07'));await pg.waitForTimeout(150);
{
  const js=await pg.$eval('#rmt tbody',e=>e.innerHTML);
  const py=execSync(`cd ${TOOLS} && python3 -c "import ramadan as R,pages4 as F,datetime as d;t=d.date(2026,10,18);s=R.season(t);rows,_=R.timetable('SBH07',s);print(''.join(F.r_row(k,x,v,s,t) for k,x,v in rows),end='')"`).toString();
  ok(js===py,'ramadan SBH07 JS == Python');
}
await pg.check('#rmt input[data-r="1"]');await pg.check('#rmt input[data-r="2"]');
ok((await pg.textContent('#rprog')).includes('2 daripada'),'ramadan tracker text: '+await pg.textContent('#rprog'));
await pg.reload({waitUntil:'networkidle'});
ok(await pg.isChecked('#rmt input[data-r="2"]')&&(await pg.inputValue('#rz'))==='SBH07','ramadan tracker + zone persisted');
for(const [k,n] of [['b',30],['bi',60]]){
  const [dl]=await Promise.all([pg.waitForEvent('download'),pg.click(`#ract button[data-ics="${k}"]`)]);
  const ics=fs.readFileSync(await dl.path(),'utf8'),rows=(await pg.$$('#rmt tbody tr')).length;
  const mg=(await pg.textContent('#rmt tbody tr:first-child td:nth-child(7)')).split(':').map(Number),hh=String(mg[0]-8).padStart(2,'0')+String(mg[1]).padStart(2,'0');
  ok((ics.match(/BEGIN:VEVENT/g)||[]).length===rows*n/30&&ics.includes('VALARM')&&new RegExp(`DTSTART:\\d{8}T${hh}00Z`).test(ics),`ramadan ics ${k}: ${rows*n/30} events, berbuka in UTC `+dl.suggestedFilename());
}
ok(pg.errs.length===0,'ramadan no errors '+pg.errs);
// official JAKIM file for the Ramadan year replaces the calculation and is labelled
{
  const c2=await browser.newContext({viewport:{width:390,height:844}});
  const data=execSync(`cd ${TOOLS} && python3 -c "
import json,datetime as d,solat as S
y=2027;n=(d.date(y,12,31)-d.date(y,1,1)).days+1
t=[[x+3 for x in S.solat_day(y,(d.date(y,1,1)+d.timedelta(i)).month,(d.date(y,1,1)+d.timedelta(i)).day,3.139,101.687)] for i in range(n)]
print(json.dumps(dict(z='WLY01',y=y,src='JAKIM e-solat',t=t,h=['']*n)))"`).toString();
  await c2.route('**/assets/data/solat/index.json',r=>r.fulfill({status:200,contentType:'application/json',body:'["WLY01-2027"]'}));
  await c2.route('**/assets/data/solat/WLY01-2027.json',r=>r.fulfill({status:200,contentType:'application/json',body:data}));
  const p2=await c2.newPage();await p2.clock.setFixedTime(new Date(TEST_DAY+'T10:00:00'));
  await p2.goto(B+'waktu-berbuka-puasa/#zon=WLY01',{waitUntil:'networkidle'});
  await p2.waitForFunction(()=>document.querySelector('#rsrc').textContent.includes('jadual rasmi'));
  const want=JSON.parse(data).t[(new Date(2027,1,8)-new Date(2027,0,1))/864e5][5];
  ok((await p2.textContent('#rmt tbody tr:first-child td:nth-child(7)'))===String(Math.floor(want/60)).padStart(2,'0')+':'+String(want%60).padStart(2,'0'),'ramadan official file replaces calculation');
  await c2.close();
}
for(const st of ['perlis','sabah']){
  pg=await open(`waktu-berbuka-puasa/${st}/`);
  ok(await raw(`waktu-berbuka-puasa/${st}/`,'#rmt tbody')===await pg.$eval('#rmt tbody',e=>e.innerHTML),`ramadan ${st}: table JS == build`);
  ok(pg.errs.length===0,`ramadan ${st}: no errors `+pg.errs);
}
{const z2=await pg.$$eval('#szt a[data-zone]',a=>a.map(x=>x.dataset.zone)[2]);await pg.click(`#szt a[data-zone="${z2}"]`);await pg.waitForTimeout(150);
 ok((await pg.textContent('#rcap')).includes(z2)&&pg.url().includes('zon='+z2),'ramadan state zone click switches to '+z2);}

// belajar solat: step player and qada calculator
pg=await open('belajar-solat/');
ok(await raw('belajar-solat/','#spc')===await pg.$eval('#spc',e=>e.innerHTML),'solat step card JS == build');
ok(await raw('belajar-solat/','#spl')===await pg.$eval('#spl',e=>e.innerHTML),'solat step list JS == build');
ok(await raw('belajar-solat/','#qsum')===await pg.$eval('#qsum',e=>e.innerHTML),'qada summary JS == build');
for(const [w,r] of [['subuh',2],['maghrib',3],['isyak',4]]){
  await pg.click(`#spw button[data-w=${w}]`);
  const n=+execSync(`cd ${TOOLS} && python3 -c "import ibadah2 as I;print(len(I.solat_steps(${r},'${w}'=='subuh')))"`).toString();
  ok((await pg.$$('#spl li')).length===n&&(await pg.textContent('#spc .spn')).includes(`Langkah 1 / ${n}`),`solat ${w}: ${n} steps`);
}
for(let i=0;i<5;i++)await pg.click('#spnext');
ok((await pg.textContent('#spc .spn')).includes('Langkah 6 /')&&pg.url().includes('langkah=6'),'solat next x5 -> step 6 '+pg.url());
const qunut=await pg.$$eval('#spl button',b=>b.map(x=>x.textContent));
await pg.click('#spw button[data-w=subuh]');ok((await pg.$$eval('#spl button',b=>b.some(x=>x.textContent.startsWith('Doa Qunut')))),'subuh has qunut');
ok(!qunut.some(x=>x.startsWith('Doa Qunut')),'isyak has no qunut');
await pg.click('#sprm');ok(await pg.$eval('#spc',e=>e.classList.contains('nr')),'rumi toggle hides rumi');
await pg.fill('#qy','2');await pg.fill('#qm','6');await pg.selectOption('#qs','2');
ok((await pg.textContent('#qsum')).includes('4,550 solat fardu')&&(await pg.textContent('#qsum')).includes('455 hari'),'qada 2y6m, 2 sets: '+await pg.textContent('#qsum'));
ok(pg.errs.length===0,'solat no errors '+pg.errs);

// belajar iqra'
pg=await open('belajar-iqra/');
ok(await raw('belajar-iqra/','#iqg')===await pg.$eval('#iqg',e=>e.innerHTML),'iqra level 1 grid JS == build');
for(const L of [2,3,4,5]){await pg.click(`#iql button[data-l="${L}"]`);await pg.click('#iqgen');
  const ok2=await pg.$$eval('#iqg .iqi',b=>b.length===12&&b.every(x=>/[ء-ي]/.test(x.querySelector('.iqa').textContent)&&/^[a-z'ḥ-]+$/.test(x.querySelector('.iqr').textContent)));
  ok(ok2,`iqra level ${L}: 12 items with arabic + rumi (${await pg.$eval('#iqg .iqi .iqr',e=>e.textContent)})`)}
await pg.click('#iql button[data-l="6"]');ok((await pg.$$('#iqg .iqi.w')).length===4,'iqra 6: 4 ayat');
await pg.click('#iqdone');await pg.click('#iqrm');ok(await pg.$eval('#iqg',e=>e.classList.contains('show')),'iqra rumi toggle');
await pg.reload({waitUntil:'networkidle'});ok((await pg.textContent('#iqprog')).includes('Iqra\' 6')&&(await pg.getAttribute('#iql button[data-l="6"]','aria-pressed'))==='true','iqra progress + level persisted');
ok(pg.errs.length===0,'iqra no errors '+pg.errs);

// belajar mengaji
pg=await open('belajar-mengaji/');
await pg.click('#hjg button[data-i="1"]');ok((await pg.textContent('#hjd')).includes('Ba')&&(await pg.textContent('#hjd')).includes('Asy-Syafatan'),'mengaji ba detail');
await pg.click('#hjg button[data-i="9"]');ok((await pg.textContent('#hjd')).includes('tidak bersambung'),'mengaji ra non-connector note');
for(const m of ['nama','huruf','bentuk','makhraj']){
  await pg.click(`#hqm button[data-m=${m}]`);await pg.click('#hqz [data-hq]');
  for(let i=0;i<10;i++){await pg.click('#hqz button[data-k] >> nth=0');await pg.click('#hqz [data-next]')}
  ok(/Markah anda: \d+ \/ 10/.test(await pg.textContent('#hqz')),`mengaji quiz ${m} completes`);
}
ok(await raw('belajar-mengaji/','#msp')===await pg.$eval('#msp',e=>e.innerHTML),'mengaji checklist JS == build');
await pg.check('#msl input[data-m=huruf]');await pg.reload({waitUntil:'networkidle'});
ok(await pg.isChecked('#msl input[data-m=huruf]')&&(await pg.textContent('#msp')).startsWith('1 /'),'mengaji checklist persisted');
ok(pg.errs.length===0,'mengaji no errors '+pg.errs);

// cari masjid: zone page times JS == build, JSON-LD (Place, Mosque list, BreadcrumbList), nearest search with mocked GPS + Overpass
{
  const fs2=await import('fs');
  const slug=fs2.readdirSync(TOOLS+'../cari-masjid/').find(f=>f.startsWith('sgr01-'));
  pg=await open(`cari-masjid/${slug}/`);
  const strip=e=>{const c=e.cloneNode(true);c.querySelectorAll('.nx').forEach(x=>x.removeAttribute('class'));return c.innerHTML};
  ok(await raw(`cari-masjid/${slug}/`,'#mtimes')===await pg.$eval('#mtimes',strip),'masjid zone: times JS == build');
  ok(/lagi|esok/.test(await pg.textContent('#mnext')),'masjid zone countdown: '+await pg.textContent('#mnext'));
  const g=JSON.parse(await pg.$eval('script[type="application/ld+json"]',s=>s.textContent))['@graph'],types=g.map(n=>n['@type']);
  ok(['Place','BreadcrumbList','FAQPage','CollectionPage'].every(t=>types.includes(t)),'masjid zone JSON-LD: '+types.join(','));
  ok(g.find(n=>n['@type']==='BreadcrumbList').itemListElement.length===3,'masjid zone breadcrumb 3 levels');
  if(fs2.existsSync(TOOLS+'../assets/data/masjid/SGR01.json')){
    const il=g.find(n=>n['@type']==='ItemList');
    ok(il&&il.itemListElement.length>0&&il.itemListElement.every(x=>['Mosque','PlaceOfWorship'].includes(x.item['@type'])&&x.item.geo.latitude),'masjid zone ItemList of Mosque/PlaceOfWorship ('+(il?il.itemListElement.length:0)+')');
    ok((await pg.$$('#senarai .mq')).length>0&&(await pg.textContent('#senarai .osm')).includes('OpenStreetMap'),'masjid zone list + OSM credit');
  }
  ok(await pg.$eval(`#kira a[href^="/waktu-solat/selangor/"]`,a=>a.getAttribute('href'))==='/waktu-solat/selangor/sgr01-shah-alam-petaling-gombak/','masjid zone links to its prayer-times zone page');
  ok(pg.errs.length===0,'masjid zone no errors '+pg.errs);
  const c3=await browser.newContext({viewport:{width:390,height:844},geolocation:{latitude:3.0738,longitude:101.5183},permissions:['geolocation']});
  const el=(id,n,la,lo,t={})=>({type:'node',id,lat:la,lon:lo,tags:{amenity:'place_of_worship',religion:'muslim',...(n?{name:n}:{}),...t}});
  const body=JSON.stringify({elements:[el(1,'Surau Al-Ikhlas',3.080,101.520),el(2,'Masjid Sultan Salahuddin Abdul Aziz Shah',3.0786,101.5206,{'addr:street':'Persiaran Masjid','addr:city':'Shah Alam'}),
    el(3,'Masjid Sultan Salahuddin Abdul Aziz Shah',3.0787,101.5206),el(4,'',3.074,101.519),{type:'way',id:5,center:{lat:3.090,lon:101.530},tags:{building:'mosque',name:'Masjid Bulatan <Seksyen 7>'}},
    el(6,'Musolla Stesen',3.070,101.515),el(7,'Tempat Solat Pasar',3.060,101.500)]});
  let hits=0;
  await c3.route('https://overpass-api.de/**',r=>{hits++;r.fulfill({status:504,body:'busy'})});  // first endpoint down -> mirror
  await c3.route('https://overpass.kumi.systems/**',r=>r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body}));
  await c3.route('https://www.e-solat.gov.my/**',r=>r.fulfill({status:200,contentType:'application/json',body:'{}'}));
  const p3=await c3.newPage();const errs=[];p3.on('pageerror',e=>errs.push(e.message));
  await p3.goto(B+'cari-masjid/',{waitUntil:'networkidle'});
  await p3.click('#mgeo');await p3.waitForSelector('#mres li');
  const names=await p3.$$eval('#mres .mqn',a=>a.map(x=>x.textContent));
  ok(hits>0&&names.length===5&&names[0]==='Musolla Stesen'&&names[1]==='Masjid Sultan Salahuddin Abdul Aziz Shah','near me: mirror used, deduped, nearest first: '+names.join(' | '));
  ok(await p3.$eval('#mres',e=>!e.querySelector('script,b')&&e.textContent.includes('<Seksyen 7>')),'near me: names escaped');
  ok(JSON.stringify(await p3.$$eval('#mres .mk',a=>a.map(x=>x.className)))===JSON.stringify(['mk s','mk m','mk s','mk m','mk t']),'near me: masjid/surau kinds');
  ok((await p3.textContent('#mstat')).includes('SGR01')&&await p3.$eval('#mstat a[href^="/cari-masjid/sgr01-"]',a=>!!a),'near me: zone detected + linked');
  ok(errs.length===0,'near me no errors '+errs);
  await c3.close();
}

// kalendar hijrah: build == JS for today; JS hijri engine == tools/hijri.py over 1950-2080; converter, age, haul, .ics
{
  pg=await open('kalendar-hijrah/');
  for(const s of ['#hbig','#har','#hmas','#hmag','#hmt','#hgrid','#hev tbody','#hsl','#hgo','#hho'])
    ok(await raw('kalendar-hijrah/',s)===await pg.$eval(s,e=>e.innerHTML),`hijri ${s} JS == build`);
  const ds=[];for(let t=Date.UTC(1950,0,1);t<Date.UTC(2080,0,1);t+=37*864e5)ds.push(new Date(t).toISOString().slice(0,10));
  ds.push('2026-01-01','2027-12-31','2028-01-10','2026-06-15','2026-06-16','2027-02-07','2027-02-08','2027-03-09','2027-03-10','2027-12-31','2028-01-01');
  const js=await pg.evaluate(ds=>ds.map(s=>{const[y,m,d]=s.split('-').map(Number);const p=document.createElement('p');return s}),ds);
  fs.writeFileSync('/tmp/hj-dates.json',JSON.stringify(ds));
  const py=JSON.parse(execSync(`cd ${TOOLS} && python3 -c "import json,datetime as d,hijri as H;print(json.dumps([list(H.g2h(d.date.fromisoformat(s))) for s in json.load(open('/tmp/hj-dates.json'))]))"`).toString());
  await pg.fill('#hg',ds[0]);
  const jsv=[];for(const s of ds){await pg.fill('#hg',s);jsv.push(await pg.textContent('#hgo'))}
  const pyv=ds.map((s,i)=>{const h=py[i];return `${s} = ${h[2]} ${['Muharam','Safar','Rabiulawal','Rabiulakhir','Jamadilawal','Jamadilakhir','Rejab','Syaaban','Ramadan','Syawal','Zulkaedah','Zulhijjah'][h[1]-1]} ${h[0]} H${h[3]?'':' (anggaran)'}`});
  const bad=ds.filter((s,i)=>jsv[i]!==pyv[i]);
  ok(bad.length===0,`hijri g2h JS == Python on ${ds.length} dates `+bad.slice(0,3));
  ok(jsv[ds.indexOf('2027-02-08')].includes('1 Ramadan 1448 H')&&!jsv[ds.indexOf('2027-02-08')].includes('anggaran'),'2027-02-08 = 1 Ramadan 1448 (official)');
  await pg.selectOption('#hhd','1');await pg.selectOption('#hhm','10');await pg.fill('#hhy','1448');
  ok((await pg.textContent('#hho')).includes('Rabu, 10 Mac 2027'),'1 Syawal 1448 -> '+await pg.textContent('#hho'));
  await pg.selectOption('#hhd','30');await pg.selectOption('#hhm','9');
  ok(/hanya ada 29 hari|Mac 2027/.test(await pg.textContent('#hho')),'30 Ramadan handled: '+await pg.textContent('#hho'));
  for(const [y,m] of [[2026,11],[2027,2],[2030,3]]){
    while(true){const t=await pg.textContent('#hmt');const want=['Januari','Februari','Mac','April','Mei','Jun','Julai','Ogos','September','Oktober','November','Disember'][m-1]+' '+y;if(t.startsWith(want))break;await pg.click('#hnext')}
    const pyg=execSync(`cd ${TOOLS} && python3 -c "import hijri as H,datetime as d;print(H.grid_html(${y},${m},d.date(2026,10,18)),end='')"`).toString();
    ok(pyg===await pg.$eval('#hgrid',e=>e.innerHTML),`hijri grid ${y}-${m} JS == Python`);
  }
  ok(await pg.$$eval('#hgrid .hc.ma',a=>a.length)>0,'grid marks sunat days');
  await pg.fill('#hlahir','1990-05-01');ok(/tahun Hijrah/.test(await pg.textContent('#hlo')),'hijri age: '+(await pg.textContent('#hlo')).slice(0,90));
  await pg.fill('#hhaul','2026-01-01');ok(/Haul cukup pada/.test(await pg.textContent('#hho2')),'haul: '+(await pg.textContent('#hho2')).slice(0,90));
  const [dl2]=await Promise.all([pg.waitForEvent('download'),pg.click('#hics')]);
  const ics2=fs.readFileSync(await dl2.path(),'utf8');ok((ics2.match(/BEGIN:VEVENT/g)||[]).length>20&&ics2.includes('Aidilfitri'),'hijri .ics events: '+(ics2.match(/BEGIN:VEVENT/g)||[]).length);
  ok(pg.errs.length===0,'hijri no errors '+pg.errs);
  ok(jsv[ds.indexOf('2026-01-01')].includes('11 Rejab 1447 H')&&!jsv[ds.indexOf('2026-01-01')].includes('anggaran'),'edge month kept official: '+jsv[ds.indexOf('2026-01-01')]);
  // a visitor in New York at 10:00 local = 22:00 in Malaysia: Malaysian day, already past Maghrib
  const c4=await browser.newContext({timezoneId:'America/New_York'});const p4=await c4.newPage();await p4.clock.setFixedTime(new Date('2026-10-18T14:00:00Z'));
  await p4.goto(B+'kalendar-hijrah/',{waitUntil:'networkidle'});
  ok((await p4.textContent('#hmas')).startsWith('Ahad, 18 Oktober 2026')&&(await p4.textContent('#hmag')).startsWith('Sudah masuk malam 8 Jamadilawal'),'hijri uses Malaysian time abroad: '+await p4.textContent('#hmag'));
  await c4.close();
}
// tahlil: personalisation, pronoun switch, shared link, view, counter, majlis mode
{
  pg=await open('tahlil-ringkas/');
  ok(await pg.$$eval('#tls li.tls',a=>a.length)>=25,'tahlil steps: '+await pg.$$eval('#tls li.tls',a=>a.length));
  ok((await pg.getAttribute('#fatihah1 button[data-play]','data-play'))==='1:1 1:2 1:3 1:4 1:5 1:6 1:7','tahlil audio refs');
  await pg.fill('#tln','Ahmad');await pg.fill('#tlb','Ismail');
  ok((await pg.textContent('#tlh')).includes('roh Allahyarham Ahmad bin Ismail: Al-Fatihah'),'hadiah personalised');
  await pg.selectOption('#tlj','p');
  ok((await pg.textContent('#tlda')).includes('لَهَا')&&(await pg.textContent('#tlh')).includes('Allahyarhamah Ahmad binti Ismail'),'pronoun switched to perempuan');
  await pg.selectOption('#tlj','ll');ok((await pg.textContent('#tldr')).includes('lahum'),'pronoun ramai');
  const py=execSync(`cd ${TOOLS} && python3 -c "import tahlil as T;print(T.hadiah('l','Ahmad','Ismail'),end='')"`).toString();
  await pg.selectOption('#tlj','l');ok((await pg.textContent('#tlh'))===py,'hadiah JS == Python');
  await pg.goto(B+'tahlil-ringkas/#nama=Siti&j=p&t=2025-03-01',{waitUntil:'networkidle'});await pg.reload({waitUntil:'networkidle'});
  ok((await pg.textContent('#tlcn'))==='Allahyarhamah Siti'&&/Haul seterusnya/.test(await pg.textContent('#tlhaul')),'shared link loads name + haul: '+await pg.textContent('#tlhaul'));
  await pg.click('#tlv button[data-v=ar]');ok(!(await pg.isVisible('#kursi .dru'))&&await pg.isVisible('#kursi .dar')&&await pg.isVisible('#hadiah .dmn'),'view Arab only');
  await pg.click('#tlv button[data-v=""]');
  for(let i=0;i<7;i++)await pg.click('#irhamna .zc');ok((await pg.textContent('#irhamna .zc')).includes('Selesai'),'irhamna counter 7');
  await pg.click('#tlbig');ok(await pg.evaluate(()=>document.body.classList.contains('tlbig'))&&(await pg.$$eval('#tls li.tls',a=>a.filter(x=>getComputedStyle(x).display!=='none').length))===1,'majlis mode shows one reading');
  await pg.keyboard.press('ArrowRight');ok((await pg.textContent('#tlpos')).startsWith('2 /'),'majlis next');
  await pg.keyboard.press('Escape');ok(!(await pg.evaluate(()=>document.body.classList.contains('tlbig'))),'majlis exit');
  ok(pg.errs.length===0,'tahlil no errors '+pg.errs);
}

// solat sunat: hub + pages; time cards JS == build and == Python for another zone; player; jenazah pronouns; hajat text; tarawih counter
{
  for(const p of ['solat-sunat/','solat-sunat/solat-dhuha/','solat-sunat/solat-isyraq/','solat-sunat/solat-tahajjud/','solat-sunat/solat-witir/']){
    pg=await open(p);
    ok(await raw(p,'#swo')===await pg.$eval('#swo',e=>e.innerHTML),`sunat ${p} time card JS == build`);
    if(p!=='solat-sunat/')ok(await raw(p,'#spc')===await pg.$eval('#spc',e=>e.innerHTML),`sunat ${p} player JS == build`);
    ok(pg.errs.length===0,`sunat ${p} no errors `+pg.errs);
  }
  for(const [p,k] of [['solat-sunat/','hub'],['solat-sunat/solat-isyraq/','isyraq'],['solat-sunat/solat-tahajjud/','tahajjud']]){
    pg=await open(p);await pg.selectOption('#swz','SBH07');await pg.waitForFunction(()=>document.querySelector('#swo').textContent.includes('SBH07'));
    const py=execSync(`cd ${TOOLS} && python3 -c "import pages7 as P,ramadan as R,datetime as d;D=d.date(2026,10,18);print(P.sw_card('${k}',R.day_times('SBH07',D)[0],R.day_times('SBH07',D+d.timedelta(1))[0],'SBH07',D),end='')"`).toString();
    ok(py===await pg.$eval('#swo',e=>e.innerHTML),`sunat ${k} card SBH07 JS == Python`);
  }
  pg=await open('solat-sunat/solat-dhuha/');
  const g=JSON.parse(await pg.$eval('script[type="application/ld+json"]',s=>s.textContent))['@graph'];
  ok(g.some(n=>n['@type']==='HowTo'&&n.step.length>10)&&g.some(n=>n['@type']==='FAQPage'),'dhuha JSON-LD HowTo + FAQ');
  await pg.click('#spnext');ok((await pg.textContent('#spc')).includes('Takbiratul Ihram'),'dhuha player next step');
  pg=await open('solat-sunat/solat-jenazah/');
  ok((await pg.textContent('#spc')).includes('Takbir 1 daripada 4'),'jenazah unit = takbir');
  await pg.selectOption('#jj','p');
  ok((await pg.textContent('#spc')).includes('هٰذِهِ الْمَيِّتَةِ')&&(await pg.textContent('#niat')).includes('hazihil-mayyitati'),'jenazah niat -> perempuan');
  for(let i=0;i<3;i++)await pg.click('#spnext');
  ok((await pg.textContent('#spc')).includes('لَهَا')&&(await pg.textContent('#spc')).includes('Takbir 3'),'jenazah takbir 3 doa -> laha');
  await pg.click('#spnext');ok((await pg.textContent('#spc')).includes('ajraha'),'jenazah takbir 4 doa -> ajraha');
  await pg.selectOption('#jj','ll');ok((await pg.textContent('#spc')).includes('ajrahum'),'jenazah ramai');
  ok(pg.errs.length===0,'jenazah no errors '+pg.errs);
  pg=await open('solat-sunat/solat-istikharah/');await pg.fill('#hjin','menerima tawaran kerja');
  ok((await pg.$$eval('.shm',a=>a.map(x=>x.textContent))).every(t=>t==='(menerima tawaran kerja)'),'istikharah hajat inserted');
  pg=await open('solat-sunat/solat-tarawih/');
  for(let i=0;i<5;i++)await pg.click('#trb');
  ok((await pg.textContent('#trs')).startsWith('Salam ke-6 daripada 10 · rakaat 11–12 · separuh'),'tarawih counter: '+await pg.textContent('#trs'));
  await pg.click('#trn button[data-n="8"]');ok((await pg.textContent('#trs')).startsWith('✓ 8 rakaat'),'tarawih 8 done');
  await pg.reload({waitUntil:'networkidle'});ok((await pg.textContent('#trs')).startsWith('✓ 8 rakaat'),'tarawih persisted');
  ok(pg.errs.length===0,'tarawih no errors '+pg.errs);
}

// jamak & qasar: calculator verdict JS == Python, stay rule, zone follows destination, jamak card JS == build/Python, two-niat player
{
  const P='solat-jamak-qasar/';
  pg=await open(P);
  for(const s of ['#jout','#swo','#spc'])ok(await raw(P,s)===await pg.$eval(s,e=>e.innerHTML),`jamak ${s} JS == build`);
  const pyv=(a,b,st)=>execSync(`cd ${TOOLS} && python3 -c "import pages8 as J,datetime as d;T={t[0]:t for t in J.towns()};print(J.verdict_html(T['${a}'],T['${b}'],${st||'None'}),end='')"`).toString();
  for(const [a,b] of [['Shah Alam','Klang'],['Seremban','Kuala Lumpur'],['Johor Bahru','Kota Kinabalu']]){
    await pg.fill('#jfrom',a);await pg.fill('#jto',b);await pg.dispatchEvent('#jmf','input');
    ok(await pg.$eval('#jout',e=>e.innerHTML)===pyv(a,b),`jamak verdict ${a}→${b} JS == Python: `+(await pg.textContent('#jout .jvh')));
  }
  await pg.fill('#jfrom','Kuala Lumpur');await pg.fill('#jto','Kota Bharu');await pg.fill('#jt1','2026-11-01');await pg.fill('#jt2','2026-11-08');await pg.dispatchEvent('#jmf','input');
  ok(await pg.$eval('#jout',e=>e.innerHTML)===pyv('Kuala Lumpur','Kota Bharu','(d.date(2026,11,1),d.date(2026,11,8))')&&(await pg.textContent('#jout')).includes('6 hari penuh'),'jamak stay ≥4 days -> mukim');
  await pg.waitForFunction(()=>document.querySelector('#swo').textContent.includes('KTN01'));
  const py=execSync(`cd ${TOOLS} && python3 -c "import pages7 as P,ramadan as R,datetime as d;D=d.date(2026,10,18);print(P.sw_card('jamak',R.day_times('KTN01',D)[0],R.day_times('KTN01',D+d.timedelta(1))[0],'KTN01',D),end='')"`).toString();
  ok(py===await pg.$eval('#swo',e=>e.innerHTML),'jamak card follows destination zone KTN01 == Python');
  ok(pg.url().includes('dari=Kuala+Lumpur')&&pg.url().includes('ke=Kota+Bharu'),'jamak hash '+pg.url());
  await pg.reload({waitUntil:'networkidle'});ok((await pg.inputValue('#jto'))==='Kota Bharu'&&(await pg.textContent('#jout')).includes('6 hari penuh'),'jamak link restores trip');
  // player: Zohor then Asar, each with its own niat
  const N=await pg.$$eval('#spl li',a=>a.length);
  const all=[];for(let i=0;i<N;i++){all.push(await pg.textContent('#spc'));await pg.click('#spnext')}
  ok(all[0].includes('مَجْمُوعًا مَعَ الْعَصْرِ جَمْعَ تَقْدِيمٍ')&&all.some(t=>t.includes('Niat Solat Kedua')&&t.includes('مَجْمُوعًا مَعَ الظُّهْرِ')),'jamak player: Zohor niat + Asar niat2');
  ok(all.some(t=>t.startsWith('Zohor 2/2'))&&all.some(t=>t.startsWith('Asar 1/2')),'jamak step labels');
  await pg.click('#spw button[data-w="mi-takhir"]');ok((await pg.textContent('#spc')).includes('جَمْعَ تَأْخِيرٍ')&&(await pg.textContent('#spc')).includes('ثَلَاثَ'),'jamak Maghrib takhir niat (3 rakaat, no qasar)');
  ok(pg.errs.length===0,'jamak no errors '+pg.errs);
}

// zakat fitrah: result + timeline JS == build/Python; asmaul husna: name of day, search, ticks, flashcards, quiz
{
  const Z='zakat-fitrah/';pg=await open(Z);
  for(const s of ['#zfo','#zfl'])ok(await raw(Z,s)===await pg.$eval(s,e=>e.innerHTML),`zakat ${s} JS == build`);
  await pg.selectOption('#zfs','kuala-lumpur');await pg.selectOption('#zft','2');await pg.fill('#zfa','3');await pg.fill('#zfk','4');await pg.dispatchEvent('#zff','input');
  const py=execSync(`cd ${TOOLS} && python3 -c "import pages9 as P;print(P.zf_result('kuala-lumpur',2,7),end='')"`).toString();
  ok(py===await pg.$eval('#zfo',e=>e.innerHTML)&&(await pg.textContent('#zfo')).includes('RM175.00')&&(await pg.textContent('#zfo')).includes('18.2 kg'),'zakat KL premium 7 orang = RM175 JS == Python');
  await pg.selectOption('#zfs','sarawak');ok((await pg.$$eval('#zft option',o=>o.length))===1&&(await pg.textContent('#zfo')).includes('RM52.50'),'zakat Sarawak single rate: '+await pg.textContent('#zfo .zft'));
  await pg.reload({waitUntil:'networkidle'});ok((await pg.inputValue('#zfs'))==='sarawak'&&(await pg.textContent('#zfo')).includes('RM52.50'),'zakat inputs persisted');
  ok((await pg.textContent('#zfl')).includes('Ramadan 1448 H bermula Isnin, 8 Februari 2027')&&(await pg.textContent('#zfl')).includes('Maghrib Selasa, 9 Mac 2027'),'zakat timeline 1448: '+(await pg.textContent('#zfl .swh')));
  ok(pg.errs.length===0,'zakat no errors '+pg.errs);
  const ZP='zakat-pendapatan/';pg=await open(ZP);
  ok(await raw(ZP,'#zpr')===await pg.$eval('#zpr',e=>e.innerHTML),'zakat pendapatan #zpr JS == build');
  ok((await pg.textContent('#zpr')).includes('RM1,500.00')&&(await pg.textContent('#zpr')).includes('kos sebenar anda RM420.00'),'zakat pendapatan RM5,000 gaji: RM1,500, cost RM420 after rebate');
  await pg.$$eval('.zpx',d=>d.forEach(x=>x.open=true));await pg.selectOption('#zps','kuala-lumpur');await pg.selectOption('#zpm','bersih');
  for(const[k,v]of[['#zpg','8000'],['#zpb','10000'],['#zpo','6000'],['#zpnk','3'],['#zpib','2400']]){await pg.fill(k,v)}
  ok((await pg.inputValue('#zpns'))==='33996'&&(await pg.inputValue('#zpd'))==='9000','zakat pendapatan KL: nisab + asas preset');
  const pyz=execSync(`cd ${TOOLS} && python3 -c "import pages10 as P;print(P.zp_result(dict(P.DEFAULT,s='kuala-lumpur',m='bersih',g=8000,b=10000,o=6000,d=9000,ai=3000,nk=3,ak=1000,ib=2400,ns=33996)),end='')"`).toString();
  ok(pyz===await pg.$eval('#zpr',e=>e.innerHTML),'zakat pendapatan bersih KL JS == Python: '+await pg.textContent('#zpr .zft').catch(()=>''));
  await pg.fill('#zpau','600');ok((await pg.inputValue('#zpns'))==='51000','zakat pendapatan gold RM600/g -> nisab RM51,000');
  await pg.fill('#zprl','50000');ok((await pg.textContent('#zpr')).includes('pelepasan RM50,000.00'),'zakat pendapatan manual relief');
  await pg.reload({waitUntil:'networkidle'});await pg.$$eval('.zpx',d=>d.forEach(x=>x.open=true));ok((await pg.inputValue('#zps'))==='kuala-lumpur'&&(await pg.inputValue('#zprl'))==='50000'&&(await pg.inputValue('#zpm'))==='bersih','zakat pendapatan inputs persisted');
  await pg.click('#kira .act button[data-act="reset"]');ok(await raw(ZP,'#zpr')===await pg.$eval('#zpr',e=>e.innerHTML),'zakat pendapatan reset == build');
  ok(pg.errs.length===0,'zakat pendapatan no errors '+pg.errs);
  pg=await open('solat-sunat/solat-hajat/');
  ok(await pg.$eval('#hjin',e=>{const p=getComputedStyle(e.parentElement);return p.display==='block'&&p.direction==='ltr'&&e.getBoundingClientRect().width>200}),'hajat input box: block, ltr, full width');
  // faraid + zakat simpanan/emas/perniagaan: build == JS, and JS == Python on random cases from zk_cases.py
  const CS=JSON.parse(execSync(`cd ${TOOLS} && python3 zk_cases.py`,{maxBuffer:1<<26}).toString());
  pg=await open('faraid/');
  ok(await raw('faraid/','#frr')===await pg.$eval('#frr',e=>e.innerHTML),'faraid #frr JS-free build sane');
  const frBad=await pg.evaluate(cs=>cs.map(([h,e,r,x],n)=>document.querySelector('#frdat')._calc(h,e,r)===x?-1:n).filter(n=>n>=0),CS.fr);
  ok(frBad.length===0,`faraid JS == Python on ${CS.fr.length} random cases`+(frBad.length?' bad: '+JSON.stringify(CS.fr[frBad[0]].slice(0,3)):''));
  await pg.fill('#frg','300000');await pg.dispatchEvent('#frf','input');
  ok(await raw('faraid/','#frr')===await pg.$eval('#frr',e=>e.innerHTML)&&await raw('faraid/','#fre')===await pg.$eval('#fre',e=>e.innerHTML),'faraid JS run == build (default case)');
  ok((await pg.textContent('#frr')).includes('RM65,000.00')&&(await pg.textContent('#frr')).includes('RM32,500.00'),'faraid example: anak lelaki RM65,000, anak perempuan RM32,500');
  await pg.selectOption('#frsx','p');ok(await pg.isVisible('#fr-su')&&!(await pg.isVisible('#fr-is')),'faraid perempuan: suami shown, isteri hidden');
  await pg.$$eval('#frf details',d=>d.forEach(x=>x.open=true));
  for(const k of['ib','bp'])await pg.uncheck('#fr-'+k);await pg.check('#fr-su');for(const k of['al','ap'])await pg.fill('#fr-'+k,'0');await pg.fill('#fr-skp','2');await pg.check('#fr-ib');
  ok((await pg.textContent('#frr')).includes("'aul kepada 8"),"faraid suami + ibu + 2 saudara perempuan: 'aul 6 -> 8");
  await pg.fill('#frws','200000');ok((await pg.textContent('#fre')).includes('wasiat RM100,000.00'),'faraid wasiat capped at 1/3: '+await pg.textContent('#fre'));
  await pg.check('#fr-dt');await pg.uncheck('#fr-ib');ok((await pg.textContent('#frr')).includes('Kes datuk bersama saudara'),'faraid datuk + saudara reported, not computed');
  await pg.reload({waitUntil:'networkidle'});ok((await pg.inputValue('#frsx'))==='p'&&await pg.isChecked('#fr-dt'),'faraid inputs persisted');
  await pg.click('#fract button[data-act="reset"]');ok(await raw('faraid/','#frr')===await pg.$eval('#frr',e=>e.innerHTML),'faraid reset == build');
  ok(pg.errs.length===0,'faraid no errors '+pg.errs);
  for(const[P_,id,dat,key,box]of[['zakat-simpanan/','#zsr','#zsdat','zs','#zsf'],['zakat-emas/','#zer','#zedat','ze','#zef'],['zakat-perniagaan/','#zbr','#zbdat','zb','#zbf']]){
    pg=await open(P_);
    const bad=await pg.evaluate(([cs,dat])=>cs.map(([i,x],n)=>document.querySelector(dat)._calc(i)===x?-1:n).filter(n=>n>=0),[CS[key],dat]);
    ok(bad.length===0,`${P_} JS == Python on ${CS[key].length} random cases`+(bad.length?' bad: '+JSON.stringify(CS[key][bad[0]][0]):''));
    await pg.dispatchEvent(box,'input');ok(await raw(P_,id)===await pg.$eval(id,e=>e.innerHTML),`${P_} JS run == build`);
    ok(pg.errs.length===0,`${P_} no errors `+pg.errs);
  }
  pg=await open('zakat-simpanan/');
  ok((await pg.textContent('#zsr')).includes('RM1,287.50'),'zakat simpanan example RM51,500 -> RM1,287.50');
  await pg.$$eval('.zpx',d=>d.forEach(x=>x.open=true));await pg.selectOption('#zss','kuala-lumpur');ok((await pg.inputValue('#zsn'))==='33996','zakat simpanan KL nisab');
  await pg.fill('#zsmula','2026-03-20');ok((await pg.textContent('#zsho')).includes('Haul cukup pada')&&(await pg.textContent('#zsho')).includes('1448 H'),'zakat simpanan haul date: '+await pg.textContent('#zsho'));
  await pg.selectOption('#zsh','m');ok((await pg.textContent('#zsho')).includes('20 Mac 2027')&&(await pg.textContent('#zsr')).includes('2.577%'),'zakat simpanan Masihi haul + 2.577%');
  await pg.reload({waitUntil:'networkidle'});ok((await pg.inputValue('#zss'))==='kuala-lumpur'&&(await pg.inputValue('#zsh'))==='m','zakat simpanan persisted');
  pg=await open('zakat-emas/');await pg.selectOption('#zes','perlis');ok((await pg.textContent('#zer')).includes('Perlis tiada uruf'),'zakat emas Perlis: worn gold counts');
  await pg.selectOption('#zes','kedah');await pg.fill('#zeg0','0');await pg.fill('#zeg1','250');await pg.selectOption('#zek1','999');
  ok((await pg.textContent('#zer')).includes('Wajib zakat emas')&&(await pg.textContent('#zer')).includes('50.00 g'),'zakat emas Kedah 250 g worn: 50 g above uruf 200 g');
  pg=await open('zakat-perniagaan/');ok((await pg.textContent('#zbr')).includes('RM2,500.00'),'zakat perniagaan example RM100,000 -> RM2,500');
  await pg.fill('#zbm','30');ok((await pg.textContent('#zbr')).includes('Belum wajib'),'zakat perniagaan 30% Muslim: RM30,000 < nisab');
  const AH='asmaul-husna/';pg=await open(AH);
  ok(await raw(AH,'#and')===await pg.$eval('#and',e=>e.innerHTML),'asmaul name of day JS == build');
  ok((await pg.$$eval('#anl .anc',a=>a.length))===99&&(await pg.$$eval('#anl .anq a',a=>a.length))>=70,'asmaul 99 cards, Quran refs: '+await pg.$$eval('#anl .anq a',a=>a.length));
  ok((await pg.getAttribute('#nama-1 .anq a','href'))==='/surah-al-fatihah/#ayat-3','Ar-Rahman -> Al-Fatihah 3');
  await pg.fill('#anq','rezeki');ok((await pg.$$eval('#anl .anc',a=>a.filter(x=>!x.hidden).map(x=>x.querySelector('.anr').textContent))).includes('Ar-Razzaq'),'asmaul search rezeki -> Ar-Razzaq');
  await pg.fill('#anq','');await pg.check('#nama-17 input');await pg.check('#nama-1 input');ok((await pg.textContent('#anp')).startsWith('2 / 99'),'asmaul ticks');
  await pg.reload({waitUntil:'networkidle'});ok(await pg.isChecked('#nama-17 input'),'asmaul ticks persisted');
  await pg.click('#anmode button[data-m="kad"]');await pg.click('#ankd');ok((await pg.textContent('#ankd')).includes('Yang Maha'),'asmaul flashcard reveal');
  await pg.click('#anmode button[data-m="kuiz"]');await pg.click('#anqz [data-aq]');
  for(let i=0;i<10;i++){await pg.click('#anqz button[data-o]');await pg.click('#anqz [data-next]')}
  ok(/Markah anda: \d+ \/ 10/.test(await pg.textContent('#anqz')),'asmaul quiz completes');
  ok(pg.errs.length===0,'asmaul no errors '+pg.errs);
}

// header: hamburger menu (popover), site search, footer subscribe form
pg=await open('belajar-iqra/');
await pg.click('.mnb');ok(await pg.isVisible('#menu a[href="/waktu-berbuka-puasa/"]'),'hamburger opens full menu');
ok(await pg.$eval('#menu a[href="/belajar-iqra/"]',a=>a.getAttribute('aria-current'))==='page','menu marks current page');
await pg.keyboard.press('Escape');ok(!(await pg.isVisible('#menu')),'Esc closes menu');
await pg.keyboard.press('Control+k');await pg.fill('#srq','yasin');await pg.waitForSelector('#srr li');
ok((await pg.textContent('#srr li:first-child strong'))==='Surah Yasin (36)','search: yasin -> Surah Yasin first');
await pg.fill('#srq','berbuka johor');await pg.waitForTimeout(150);
ok((await pg.textContent('#srr li:first-child strong')).includes('Johor'),'search: berbuka johor -> state page');
await pg.keyboard.press('Enter');await pg.waitForURL(/waktu-berbuka-puasa\/johor\//);ok(true,'search Enter navigates to first result');
ok((await pg.getAttribute('footer .fi-form','action')).startsWith('https://api.follow.it/'),'footer subscribe form');
ok(pg.errs.length===0,'header no errors '+pg.errs);

// per-zone pages (tools/pages14.py) and per-state zakat fitrah (tools/pages9.py)
{const ZS='waktu-solat/selangor/sgr01-shah-alam-petaling-gombak/';pg=await open(ZS);
ok(await raw(ZS,'#stimes')===(await pg.$eval('#stimes',e=>e.innerHTML)).replace(' class="nx"',''),'solat zone page: times JS == build');
ok(await raw(ZS,'#smon tbody')===await pg.$eval('#smon tbody',e=>e.innerHTML),'solat zone page: month JS == build');
await pg.selectOption('#sc','SGR03');await pg.waitForURL(/sgr03-klang-kuala-langat\//);ok(true,'solat zone select opens that zone page');
ok(pg.errs.length===0,'solat zone no errors '+pg.errs);
const ZR='waktu-berbuka-puasa/johor/jhr04-batu-pahat-muar-segamat/';pg=await open(ZR);
ok(await raw(ZR,'#rmt tbody')===await pg.$eval('#rmt tbody',e=>e.innerHTML),'berbuka zone page: imsakiyah JS == build');
// scroll first and let it settle: newer Chromium clicked beside the link while the page was still moving
await pg.locator('#szt a[data-zone="JHR02"]').scrollIntoViewIfNeeded();await pg.waitForTimeout(500);
await pg.click('#szt a[data-zone="JHR02"]');await pg.waitForURL(/jhr02-johor-bahru-kota-tinggi\//);ok(true,'berbuka zone table opens that zone page');
pg=await open('waktu-berbuka-puasa/johor/');await pg.click('#szt a[data-zone="JHR02"]');await pg.waitForTimeout(300);
ok(pg.url().includes('/waktu-berbuka-puasa/johor/#zon=JHR02')&&(await pg.inputValue('#rz'))==='JHR02','state page zone click still switches in place');
const ZF='zakat-fitrah/kedah/';pg=await open(ZF);
ok((await pg.inputValue('#zfs'))==='kedah'&&(await pg.textContent('#zfo')).includes('Kedah'),'zakat fitrah state page keeps its state over the saved one');
await pg.fill('#zfa','5');await pg.fill('#zfk','0');ok((await pg.textContent('#zfo')).includes('RM45.00'),'zakat fitrah Kedah 5 x RM9 = RM45');
ok(pg.errs.length===0,'zakat state no errors '+pg.errs);}

// khatam link -> static surah page at that ayah; its "Dengar" button opens the reader there
pg=await open('jadual-khatam-al-quran/');
await pg.click('#kt tbody tr:nth-child(2) a');await pg.waitForURL(/surah-al-baqarah\/#ayat-142$/,{waitUntil:'commit'});
ok(await pg.isVisible('#ayat-142'),'khatam link opens the static surah page '+pg.url());
await pg.click('#ayat-142 [data-dengar]');await pg.waitForSelector('dialog.rd[open]');await pg.waitForFunction(()=>document.querySelector('dialog.rd #ayat-142'));
ok(pg.url().endsWith('/#surah-2-ayat-142'),'Dengar button opens the reader '+pg.url());
ok(pg.errs.length===0,'reader no errors '+pg.errs);
// home cards: a crawlable /surah-x/ link that a plain click opens in the reader; Ctrl+click keeps the browser's new tab
pg=await open('');
ok((await pg.$$eval('#grid a.m',a=>a.filter(x=>/^\/surah-[a-z0-9-]+\/$/.test(x.getAttribute('href'))).length))===114,'home: 114 path-based surah links');
await pg.click('#grid li[data-n="36"] a.m');await pg.waitForSelector('dialog.rd[open]');
ok(pg.url().endsWith('/#surah-36'),'home card opens the reader '+pg.url());
// The browser's own tab list is asked, not Playwright's page.url(): on the CI runner that stays empty for some background tabs.
const cdp=await browser.newBrowserCDPSession();const yasinTab=async()=>(await cdp.send('Target.getTargets')).targetInfos.find(x=>x.type==='page'&&/\/surah-yasin\/$/.test(x.url)&&x.title.includes('Surah Yasin'));
for(let n=1;n<=8;n++){const pg2=await open('');
await pg2.click('#grid li[data-n="36"] a.m',{modifiers:['Control']});
let tab=null;for(let k=0;k<100&&!tab;k++){tab=await yasinTab();if(!tab)await pg2.waitForTimeout(100)}
ok(tab&&pg2.url()===B,'home card Ctrl+click opens the static page in a new tab, home stays put'+(tab?'':': '+JSON.stringify((await cdp.send('Target.getTargets')).targetInfos.filter(x=>x.type==='page').map(x=>[x.url,x.title])))+' (Playwright: '+JSON.stringify(ctx.pages().map(x=>x.url()).slice(-1))+')');
if(tab)await cdp.send('Target.closeTarget',{targetId:tab.targetId});for(let k=0;k<30&&await yasinTab();k++)await pg2.waitForTimeout(100);await pg2.close()}
// copy-anchor button
await ctx.grantPermissions(['clipboard-read','clipboard-write']);
pg=await open('surah-al-ikhlas/');await pg.click('#ayat-2 .cpa');
await pg.waitForFunction(()=>navigator.clipboard.readText().then(t=>t.endsWith('/surah-al-ikhlas/#ayat-2')));ok(true,'copy button copies the ayah link');
ok(pg.errs.length===0,'surah page no errors '+pg.errs);
// quick-jump pill bar: sticks under the header, marks the section on screen, target not hidden behind the bars
pg=await open('doa-harian/');
{const n=await pg.$$eval('.qj a',a=>a.length);const i=n-1;const id=await pg.$eval('.qj li:last-child a',a=>a.hash.slice(1));
await pg.$eval('.qj li:last-child a',a=>a.click());await pg.waitForFunction(i=>document.querySelectorAll('.qj a')[i].hasAttribute('aria-current'),i);
const g=await pg.evaluate(id=>({bar:document.querySelector('.qj').getBoundingClientRect(),hd:document.querySelector('header').getBoundingClientRect(),sec:document.getElementById(id).getBoundingClientRect()}),id);
ok(Math.abs(g.bar.top-g.hd.bottom)<=2,'pill bar sticks under the header ('+g.bar.top+' / '+g.hd.bottom+')');
ok(g.sec.top>=g.bar.bottom-1,'jump target clears the pill bar ('+g.sec.top+' / '+g.bar.bottom+')');}
ok((await pg.$$eval('#doa-khusus a',a=>new Set(a.map(x=>x.pathname)).size))>=27,'doa hub lists all 27 doa pages');
// learning path: progress is read from the tools' own storage
pg=await open('belajar/');
await pg.evaluate(()=>['mengaji','iqra','belajar'].forEach(k=>localStorage.removeItem('ilmq:'+k)));await pg.reload({waitUntil:'networkidle'}); // left by the tests above
ok((await pg.$$('#blg li.now')).length===0&&(await pg.$$eval('.blt',b=>b.every(x=>x.textContent==='Belum bermula'))),'belajar: nothing started yet');
await pg.click('#blg [data-done="tajwid"]');
ok(await pg.$eval('#blg li:first-child',l=>l.classList.contains('now'))&&(await pg.textContent('#bln')).startsWith('Langkah seterusnya'),'belajar: next step is marked after a tick');
await pg.evaluate(()=>localStorage.setItem('ilmq:iqra',JSON.stringify({d:[1,2]})));await pg.reload({waitUntil:'networkidle'});
ok((await pg.$eval('[data-step="iqra"] .blt',b=>b.textContent)).startsWith('2 / 6')&&(await pg.textContent('[data-done="tajwid"]')).includes('Selesai'),'belajar: progress persisted and read from the Iqra tool');
ok(pg.errs.length===0,'belajar no errors '+pg.errs);
// Blogger CTA: a path link plus the audio button
{const p=await ctx.newPage();await ctx.route('https://www.ilmualam.com/**',r=>r.fulfill({contentType:'text/html',body:'<!doctype html><title>x</title><div class="post-body entry-content"><p>a</p><h2>b</h2></div>'}));
await p.goto('https://www.ilmualam.com/2025/12/surah-al-ikhlas-rumi.html');await p.addScriptTag({url:B+'assets/js/surah-cta.js'}).catch(async()=>p.addScriptTag({content:(await import('fs')).readFileSync(TOOLS+'../assets/js/surah-cta.js','utf8')}));
ok((await p.getAttribute('.ilmq-cta__btn','href'))==='https://quran.ilmualam.com/surah-al-ikhlas/'&&await p.isVisible('.ilmq-cta__play'),'CTA links to /surah-al-ikhlas/ with an audio button');
ok((await p.$$eval('.ilmq-cta a',a=>a.filter(x=>x.hash).length))===0,'CTA has no hash link');await p.close();}
// nama bayi islam: generator, filter, checker, shortlist, shared link
pg=await open('nama-bayi-islam/');
await pg.click('#nbgo');await pg.waitForFunction(()=>document.querySelectorAll('#nbgr li.nbf').length===12);
ok((await pg.textContent('#nbgr .nbff')).startsWith('Muhammad '),'nama: generator Muhammad + 2');
await pg.fill('#nblq','aisyah');await pg.waitForFunction(()=>/daripada \d+ nama/.test(document.querySelector('#nbln').textContent)&&document.querySelector('#nblr .nbn').textContent==='Aisyah');
ok(true,'nama: search finds Aisyah first');
await pg.fill('#nbkq','Abdul Nabi bin Ali');await pg.click('#nbkf button[type=submit]');
ok((await pg.textContent('#nbkr')).includes('bukan Asmaul Husna'),'nama: checker flags Abdul + non-Asmaul');
await pg.fill('#nbkq','Rahman');await pg.click('#nbkf button[type=submit]');
ok((await pg.textContent('#nbkr')).includes('khusus bagi Allah'),'nama: checker flags names reserved for Allah');
await pg.click('#nblr li:first-child .nbs');ok((await pg.textContent('#simpan .nbcnt'))==='1','nama: shortlist saves');
await pg.reload({waitUntil:'networkidle'});ok((await pg.textContent('#simpan .nbcnt'))==='1','nama: shortlist persisted');
ok(pg.errs.length===0,'nama no errors '+pg.errs);
await browser.close();
