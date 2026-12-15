"""ตู้กระจกคุกกี้เสี่ยงโชครายวันบนเว็บ — popup กลางจอ พื้นหลังดำโปร่ง (Pie 15 ธ.ค.)
หมุน → คุกกี้หล่นลงถาด → ลอยขึ้นกลางจอ → กดแกะ → กระดาษเสี่ยงโชคบอกว่าได้เท่าไหร่
สุ่ม/จ่ายรางวัล/กันหมุนซ้ำ ทำที่ฝั่งเซิฟทั้งหมด (bot.py WebShop.wheel_*) · ผลตัดสินก่อนเริ่มอนิเมชัน
หน้านี้แค่แสดงผล (การแกะเป็นแค่ฉากเฉลย) · ไม่โชว์เรทออกที่ไหนเลย (API ไม่ส่งน้ำหนักให้หน้าเว็บ)"""

DIALOG = """<dialog id='wheelDlg' class='wheel-dlg' aria-labelledby='wTitle'>
<div class='wbox'>
 <button type='button' class='wclose' id='wClose' aria-label='ปิด'>✕</button>
 <h3 id='wTitle'>🍪 ตู้คุกกี้เสี่ยงโชครายวัน</h3>
 <div class='wstage' id='wStage'>
  <div class='wcab' id='wCab'><div class='wpile' id='wPile'></div><i class='wshine'></i></div>
  <div class='wbase'><i class='wknob' id='wKnob'></i><i class='wslot'></i></div>
  <div class='wprize' id='wPrize' role='button' tabindex='-1' aria-label='แตะเพื่อแกะคุกกี้'>
   <div class='wck'><i class='wh wl'></i><i class='wh wr'></i></div>
   <span class='wtap' aria-hidden='true'>แตะเพื่อแกะ</span>
  </div>
  <div class='wslip' id='wSlip' aria-live='polite'><small id='wSlipL'></small><b id='wSlipN'></b><em>คุกกี้</em></div>
 </div>
 <p class='wmsg' id='wMsg' role='status'>กำลังโหลด…</p>
 <button type='button' class='wgo' id='wGo' disabled>หมุนเลย</button>
 <p class='wbal' id='wBal'></p>
</div></dialog>"""

CSS = """
.wheel-dlg{width:min(460px,calc(100vw - 20px));max-height:calc(100vh - 20px);padding:0;border:0!important;background:transparent!important;box-shadow:none!important;outline:0;color:#fff;overflow:visible}
.wheel-dlg::backdrop{background:rgba(0,0,0,.78)}
.wheel-dlg .wbox{position:relative;display:grid;justify-items:center;gap:12px;padding:8px 8px 18px;text-align:center}
.wheel-dlg h3{margin:0;font:26px/1.1 var(--f-px,inherit);color:#fff;text-shadow:0 2px 0 #000;background:none;padding:0}
.wheel-dlg .wclose{position:absolute;right:4px;top:0;width:38px;height:38px;border:2px solid #fff;border-radius:50%;background:rgba(0,0,0,.5);color:#fff;font:700 18px/1 sans-serif;cursor:pointer;z-index:9}
.wstage{position:relative;width:min(320px,78vw);aspect-ratio:4/5;margin-top:6px}
.wcab{position:absolute;left:0;right:0;top:0;bottom:19%;border:6px solid #fff;border-radius:22px 22px 6px 6px;overflow:hidden;
 background:linear-gradient(160deg,rgba(150,215,255,.34),rgba(255,255,255,.07) 55%,rgba(255,170,220,.16));
 box-shadow:0 0 0 4px #000,0 0 40px rgba(255,200,80,.45),inset 0 0 30px rgba(255,255,255,.18);transition:opacity .6s}
.wshine{position:absolute;top:-10%;left:14%;width:16%;height:130%;background:linear-gradient(90deg,rgba(255,255,255,.0),rgba(255,255,255,.42),rgba(255,255,255,0));transform:rotate(16deg);pointer-events:none}
.wpile{position:absolute;inset:auto 0 0 0;height:62%}
.wpile i{position:absolute;width:21%;aspect-ratio:1.45;border:2px solid #5a3410;border-radius:52% 52% 46% 46%/68% 68% 36% 36%;
 background:radial-gradient(ellipse at 35% 28%,#ffe0a0,#e5a03c 62%,#b96f1d);box-shadow:inset -3px -4px 0 rgba(90,52,16,.28)}
.wbase{position:absolute;left:-3%;right:-3%;bottom:0;height:21%;border:5px solid #000;border-radius:8px 8px 16px 16px;
 background:linear-gradient(#ff9ec7,#e0679f);box-shadow:0 5px 0 #000,inset 0 4px 0 rgba(255,255,255,.4)}
.wslot{position:absolute;left:30%;right:30%;bottom:14%;height:46%;border:4px solid #000;border-radius:8px;background:#1a0d08;box-shadow:inset 0 6px 10px rgba(0,0,0,.8)}
.wknob{position:absolute;left:9%;top:50%;width:13%;aspect-ratio:1;margin-top:-6.5%;border:4px solid #000;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3b0,#ffb347 70%);box-shadow:0 3px 0 #000}
.wknob::after{content:'';position:absolute;left:46%;top:12%;width:8%;height:76%;background:#000;border-radius:2px}
.wprize{position:absolute;left:50%;top:26%;width:30%;aspect-ratio:1.45;z-index:4;opacity:0;pointer-events:none;transform:translate(-50%,-50%) scale(.6);outline:0}
.wck{position:absolute;inset:0}
.wh{position:absolute;inset:0;border:3px solid #5a3410;border-radius:52% 52% 46% 46%/68% 68% 36% 36%;
 background:radial-gradient(ellipse at 35% 28%,#ffe9b4,#eba63f 60%,#b96f1d);box-shadow:inset -5px -6px 0 rgba(90,52,16,.28);transition:transform .8s cubic-bezier(.2,.8,.2,1),opacity .9s .1s}
.wh::after{content:'';position:absolute;left:14%;right:14%;top:44%;height:26%;border-radius:50%;background:rgba(120,64,12,.28)}
.wl{clip-path:polygon(0 0,54% 0,46% 22%,56% 44%,46% 66%,54% 100%,0 100%)}
.wr{clip-path:polygon(54% 0,100% 0,100% 100%,54% 100%,46% 66%,56% 44%,46% 22%)}
.wtap{position:absolute;left:50%;top:100%;margin-top:10px;transform:translateX(-50%) scale(.6);white-space:nowrap;padding:4px 12px;border:2px solid #000;border-radius:999px;background:#fff;color:#2a1a08;font:800 12px/1.2 var(--f-ui,sans-serif);opacity:0;transition:opacity .3s}
.wslip{position:absolute;left:50%;top:42%;z-index:3;width:78%;display:grid;gap:2px;justify-items:center;padding:16px 10px 14px;border:3px solid #000;border-radius:6px;
 background:repeating-linear-gradient(#fffdf2 0 26px,#f3ecd0 26px 27px);color:#2a1a08;box-shadow:0 5px 0 #000,0 0 40px rgba(255,220,120,.8);
 transform:translate(-50%,-50%) scale(.2);opacity:0;pointer-events:none}
.wslip small{font:700 13px/1.3 var(--f-ui,sans-serif);max-width:100%;overflow-wrap:anywhere}
.wslip b{font:900 44px/1.05 var(--f-ui,sans-serif);color:#c2410c}
.wslip em{font:800 16px/1 var(--f-ui,sans-serif);font-style:normal}
.wmsg{margin:0;font:600 17px/1.5 var(--f-ui,sans-serif);min-height:1.5em}
.wgo{padding:12px 34px;border:3px solid #000;border-radius:999px;background:#ffb347;color:#2a1a08;font:800 20px/1 var(--f-ui,sans-serif);cursor:pointer;box-shadow:0 4px 0 #000}
.wgo:disabled{opacity:.5;cursor:default;box-shadow:none}
.wbal{margin:0;font:600 14px/1.4 var(--f-ui,sans-serif);opacity:.85}
/* ลำดับฉาก: spin(เขย่า) → drop(หล่นถาด) → float(ลอยขึ้น) → ready(กดแกะ) → crack(แตก) → shown(เฉลย) */
.s-spin .wcab{animation:wshake .16s linear infinite}
.s-spin .wknob{animation:wturn 1.4s ease-in-out}
@keyframes wshake{0%,100%{transform:translateX(0) rotate(0)}25%{transform:translateX(-4px) rotate(-.8deg)}75%{transform:translateX(4px) rotate(.8deg)}}
@keyframes wturn{to{transform:rotate(540deg)}}
.s-spin .wpile i{animation:wjig .3s ease-in-out infinite alternate}
@keyframes wjig{to{translate:0 -10px}}
.s-drop .wprize,.s-float .wprize,.s-ready .wprize,.s-crack .wprize{opacity:1}
.wprize.at-top{top:26%;transform:translate(-50%,-50%) scale(.6)}
.s-drop .wprize{top:84%;transform:translate(-50%,-50%) scale(.7);transition:top .85s cubic-bezier(.55,0,1,.7),transform .85s}
.s-float .wprize,.s-ready .wprize,.s-crack .wprize{top:44%;transform:translate(-50%,-50%) scale(2.3);transition:top 1.1s cubic-bezier(.2,.8,.2,1),transform 1.1s cubic-bezier(.2,.8,.2,1)}
.s-float .wcab,.s-ready .wcab,.s-crack .wcab,.s-shown .wcab{opacity:.28}
.s-ready .wprize{pointer-events:auto;cursor:pointer;animation:wbob 1.3s ease-in-out infinite;filter:drop-shadow(0 0 14px rgba(255,214,102,.95))}
.s-ready .wtap{opacity:1;animation:wblink 1s ease-in-out infinite}
@keyframes wbob{0%,100%{translate:0 0;rotate:-3deg}50%{translate:0 -9px;rotate:3deg}}
@keyframes wblink{50%{transform:translateX(-50%) scale(.6) translateY(3px)}}
.s-crack .wprize{animation:wwig .35s ease-in-out}
@keyframes wwig{0%,100%{rotate:0deg}25%{rotate:-9deg}75%{rotate:9deg}}
.s-crack .wl,.s-shown .wl{transform:translate(-90%,40%) rotate(-24deg);opacity:0}
.s-crack .wr,.s-shown .wr{transform:translate(90%,40%) rotate(24deg);opacity:0}
.s-crack .wslip,.s-shown .wslip{opacity:1;transform:translate(-50%,-50%) scale(1);transition:transform .7s cubic-bezier(.2,1.4,.4,1) .45s,opacity .3s .45s}
.s-shown .wprize{opacity:0}
.reduce .wprize,.reduce .wh,.reduce .wslip{transition:none!important;animation:none!important}
"""

JS = r"""
(()=>{const dlg=document.getElementById('wheelDlg');if(!dlg)return;
const S=JSON.parse(document.getElementById('state').textContent);
const $=id=>document.getElementById(id),stage=$('wStage'),prize=$('wPrize'),pile=$('wPile'),msg=$('wMsg'),go=$('wGo'),bal=$('wBal');
const still=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
let data=null,busy=false,won=null,state='idle',timers=[];
const fmt=n=>Number(n).toLocaleString();
const when=ts=>new Date(ts*1000).toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'});
const later=(f,ms)=>{timers.push(setTimeout(f,still()?30:ms));};
const KEY=()=>'wheel-opened-'+(data?data.reset:'');
const wasOpened=()=>{try{return localStorage.getItem(KEY())==='1';}catch(e){return false;}};
const markOpened=()=>{try{localStorage.setItem(KEY(),'1');}catch(e){}};
function setState(s){state=s;stage.className='wstage'+(s==='idle'?'':' s-'+s)+(still()?' reduce':'');
 prize.tabIndex=s==='ready'?0:-1;}
function buildPile(){pile.textContent='';
 for(let i=0;i<16;i++){const c=document.createElement('i'),r=(i*53)%100;
  c.style.left=((i%5)*19+(i%2?2:-3)+3)+'%';c.style.bottom=(Math.floor(i/5)*26+(i%3)*4-4)+'%';
  c.style.transform='rotate('+(r%50-25)+'deg)';c.style.filter='hue-rotate('+((i%4)*-6)+'deg)';pile.appendChild(c);}}
async function api(method){
 const o={method,credentials:'same-origin',headers:{}};
 if(method==='POST'){o.headers={'Content-Type':'application/json','X-CSRF-Token':S.csrf};o.body='{}';}
 const r=await fetch('/api/wheel',o);let d={};try{d=await r.json();}catch(e){}
 if(r.status===401){location.reload();}
 return{r,d};}
function topBal(n){const t=document.querySelector('#topBal');if(t)t.textContent=fmt(n);}
function result(done){
 $('wSlipL').textContent=done.label;const n=$('wSlipN'),to=Number(done.cookies)||0;
 if(still()||to<2){n.textContent=fmt(to);return;}
 const t0=performance.now();(function f(t){const k=Math.min(1,(t-t0)/900);n.textContent=fmt(Math.round(to*k));if(k<1)requestAnimationFrame(f);})(t0);}
function settle(){ // หลังแกะแล้ว
 busy=false;go.disabled=true;go.textContent='เปิดไปแล้ววันนี้';
 msg.textContent='วันนี้ได้ '+fmt(won.cookies)+' คุกกี้ ('+won.label+') · เปิดใหม่ได้ตอน '+when(data.reset);
 bal.textContent='คุกกี้ของคุณ '+fmt(data.balance)+' 🍪';topBal(data.balance);}
function crack(){
 if(state!=='ready'||!won)return;
 setState('crack');result(won);markOpened();
 later(()=>{setState('shown');settle();},1500);}
function drop(){ // ผลถูกตัดสินที่เซิฟแล้ว ตรงนี้เป็นแค่ฉาก
 setState('spin');msg.textContent='กำลังหมุนตู้…';
 later(()=>{void stage.offsetWidth;setState('drop');msg.textContent='คุกกี้หล่นลงมาแล้ว!';},1500);
 later(()=>{setState('float');},2500);
 later(()=>{setState('ready');msg.textContent='แตะคุกกี้เพื่อแกะดูเลย 🥠';busy=false;},3700);}
function show(){
 timers.forEach(clearTimeout);timers=[];buildPile();
 bal.textContent='คุกกี้ของคุณ '+fmt(data.balance)+' 🍪';
 if(!data.open){setState('idle');msg.textContent='ตู้ยังไม่เปิด รอแอดมินตั้งรางวัลก่อนนะ';go.disabled=true;return;}
 if(data.done){won=data.done;go.disabled=true;go.textContent='หมุนไปแล้ววันนี้';
  if(wasOpened()){setState('idle');stage.classList.add('s-shown');result(won);state='shown';settle();return;}
  bal.textContent='';setState('ready');msg.textContent='คุกกี้รอแกะอยู่! แตะเลย 🥠';return;}
 won=null;setState('idle');msg.textContent='หมุนได้วันละ 1 ครั้ง กดเลย!';go.disabled=false;go.textContent='หมุนเลย';}
async function load(){setState('idle');buildPile();msg.textContent='กำลังโหลด…';go.disabled=true;
 try{const {d}=await api('GET');if(!d.ok)throw 0;data=d;show();}
 catch(e){msg.textContent='โหลดตู้ไม่ได้ ลองใหม่อีกครั้ง';}}
go.addEventListener('click',async()=>{
 if(busy||!data||data.done)return;busy=true;go.disabled=true;msg.textContent='กำลังหมุน…';
 let res;try{res=await api('POST');}catch(e){res=null;}
 if(!res||!res.d.ok){busy=false;msg.textContent=(res&&res.d.error)||'หมุนไม่สำเร็จ ลองใหม่อีกครั้ง';go.disabled=false;return;}
 const d=res.d;won={label:d.prize.label,cookies:d.prize.cookies};
 data.done=won;data.balance=d.balance;data.reset=d.reset;
 go.textContent='หมุนไปแล้ววันนี้';bal.textContent='';
 drop();});
prize.addEventListener('click',crack);
prize.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();crack();}});
$('wClose').addEventListener('click',()=>dlg.close());
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close();});
dlg.addEventListener('close',()=>{timers.forEach(clearTimeout);timers=[];
 if(busy&&state!=='idle'&&won){busy=false;} // ปิดกลางฉาก: ครั้งหน้าที่เปิดจะเห็นคุกกี้รอแกะ (ผลเก็บที่เซิฟแล้ว)
 if(data&&data.done&&wasOpened())topBal(data.balance);});
document.addEventListener('click',e=>{const a=e.target.closest('[data-wheel]');if(!a)return;e.preventDefault();
 if(typeof dlg.showModal==='function'){dlg.showModal();load();}});
})();
"""
