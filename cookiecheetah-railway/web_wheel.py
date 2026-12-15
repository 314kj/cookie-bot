"""วงล้อคุกกี้รายวันบนเว็บ — popup กลางจอ พื้นหลังดำโปร่ง (Pie 15 ธ.ค.)
สุ่ม/จ่ายรางวัล/กันหมุนซ้ำ ทำที่ฝั่งเซิฟทั้งหมด (bot.py WebShop.wheel_*) · หน้านี้แค่แสดงผลหมุน"""

DIALOG = """<dialog id='wheelDlg' class='wheel-dlg' aria-labelledby='wTitle'>
<div class='wbox'>
 <button type='button' class='wclose' id='wClose' aria-label='ปิด'>✕</button>
 <h3 id='wTitle'>🎡 วงล้อคุกกี้รายวัน</h3>
 <div class='wstage'><div class='wptr' aria-hidden='true'></div><div class='wheel' id='wWheel'></div></div>
 <p class='wmsg' id='wMsg' role='status'>กำลังโหลด…</p>
 <button type='button' class='wgo' id='wGo' disabled>หมุนเลย</button>
 <p class='wbal' id='wBal'></p>
</div></dialog>"""

CSS = """
.wheel-dlg{width:min(460px,calc(100vw - 20px));max-height:calc(100vh - 20px);padding:0;border:0!important;background:transparent!important;box-shadow:none!important;outline:0;color:#fff;overflow:visible}
.wheel-dlg::backdrop{background:rgba(0,0,0,.78)}
.wheel-dlg .wbox{position:relative;display:grid;justify-items:center;gap:12px;padding:8px 8px 18px;text-align:center}
.wheel-dlg h3{margin:0;font:28px/1.1 var(--f-px,inherit);color:#fff;text-shadow:0 2px 0 #000;background:none;padding:0}
.wheel-dlg .wclose{position:absolute;right:4px;top:0;width:38px;height:38px;border:2px solid #fff;border-radius:50%;background:rgba(0,0,0,.5);color:#fff;font:700 18px/1 sans-serif;cursor:pointer}
.wstage{position:relative;width:min(340px,80vw);aspect-ratio:1;margin-top:6px}
.wheel{position:absolute;inset:0;border-radius:50%;border:6px solid #fff;box-shadow:0 0 0 4px #000,0 0 40px rgba(255,200,80,.55);overflow:hidden}
.wheel span{position:absolute;left:50%;top:50%;width:46%;transform-origin:0 0;font:700 13px/1.1 var(--f-ui,sans-serif);color:#2a1a08;text-align:right;padding-right:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;box-sizing:border-box}
.wptr{position:absolute;left:50%;top:-14px;z-index:2;transform:translateX(-50%);width:0;height:0;border-left:15px solid transparent;border-right:15px solid transparent;border-top:30px solid #fff;filter:drop-shadow(0 2px 0 #000)}
.wmsg{margin:0;font:600 17px/1.5 var(--f-ui,sans-serif);min-height:1.5em}
.wgo{padding:12px 34px;border:3px solid #000;border-radius:999px;background:#ffb347;color:#2a1a08;font:800 20px/1 var(--f-ui,sans-serif);cursor:pointer;box-shadow:0 4px 0 #000}
.wgo:disabled{opacity:.5;cursor:default;box-shadow:none}
.wbal{margin:0;font:600 14px/1.4 var(--f-ui,sans-serif);opacity:.85}
"""

JS = r"""
(()=>{const dlg=document.getElementById('wheelDlg');if(!dlg)return;
const S=JSON.parse(document.getElementById('state').textContent);
const $=id=>document.getElementById(id),wheel=$('wWheel'),msg=$('wMsg'),go=$('wGo'),bal=$('wBal');
const COL=['#ffb347','#ff9ec7','#8fdcf2','#b5e87d','#cfb0ff','#ffe066'];
let data=null,busy=false,seg={};
const fmt=n=>Number(n).toLocaleString();
const when=ts=>new Date(ts*1000).toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'});
async function api(method){
 const o={method,credentials:'same-origin',headers:{}};
 if(method==='POST'){o.headers={'Content-Type':'application/json','X-CSRF-Token':S.csrf};o.body='{}';}
 const r=await fetch('/api/wheel',o);let d={};try{d=await r.json();}catch(e){}
 if(r.status===401){location.reload();}
 return{r,d};}
function build(p){
 wheel.textContent='';wheel.style.transition='none';wheel.style.transform='rotate(0deg)';
 let a=0,stops=[];seg={};
 p.forEach((x,i)=>{const w=x.pct*3.6,c=COL[i%COL.length];
  stops.push(c+' '+a+'deg '+(a+w)+'deg');seg[x.id]=a+w/2;
  const s=document.createElement('span');s.textContent=x.label;
  const m=a+w/2;
  if(m>180){s.style.transform='rotate('+(m+90)+'deg) translate(-100%,-50%)';s.style.textAlign='left';s.style.padding='0 0 0 8px';}
  else s.style.transform='rotate('+(m-90)+'deg) translateY(-50%)';
  wheel.appendChild(s);a+=w;});
 wheel.style.background='conic-gradient('+stops.join(',')+')';}
function show(){
 bal.textContent='คุกกี้ของคุณ '+fmt(data.balance)+' 🍪';
 if(!data.open){msg.textContent='วงล้อยังไม่เปิด รอแอดมินตั้งรางวัลก่อนนะ';go.disabled=true;return;}
 if(data.done){msg.textContent='วันนี้ได้ '+fmt(data.done.cookies)+' คุกกี้ ('+data.done.label+') · หมุนใหม่ได้ตอน '+when(data.reset);go.disabled=true;go.textContent='หมุนไปแล้ววันนี้';return;}
 msg.textContent='หมุนได้วันละ 1 ครั้ง กดเลย!';go.disabled=false;go.textContent='หมุนเลย';}
async function load(){msg.textContent='กำลังโหลด…';go.disabled=true;
 try{const {d}=await api('GET');if(!d.ok)throw 0;data=d;build(d.prizes);show();}
 catch(e){msg.textContent='โหลดวงล้อไม่ได้ ลองใหม่อีกครั้ง';}}
go.addEventListener('click',async()=>{
 if(busy||!data||data.done)return;busy=true;go.disabled=true;msg.textContent='กำลังหมุน…';
 let res;try{res=await api('POST');}catch(e){res=null;}
 if(!res||!res.d.ok){busy=false;msg.textContent=(res&&res.d.error)||'หมุนไม่สำเร็จ ลองใหม่อีกครั้ง';go.disabled=false;return;}
 const d=res.d,c=seg[d.prize.id]!=null?seg[d.prize.id]:0,still=matchMedia('(prefers-reduced-motion: reduce)').matches;
 wheel.style.transition=still?'none':'transform 4.4s cubic-bezier(.12,.7,.1,1)';
 wheel.style.transform='rotate('+(360*6-c)+'deg)';
 setTimeout(()=>{busy=false;data.done={label:d.prize.label,cookies:d.prize.cookies};data.balance=d.balance;data.reset=d.reset;
  show();msg.textContent=(d.fresh?'🎉 ได้ ':'วันนี้ได้ ')+fmt(d.prize.cookies)+' คุกกี้! ('+d.prize.label+')';
  const t=document.querySelector('#topBal');if(t)t.textContent=fmt(d.balance);},still?50:4600);});
$('wClose').addEventListener('click',()=>dlg.close());
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close();});
document.addEventListener('click',e=>{const a=e.target.closest('[data-wheel]');if(!a)return;e.preventDefault();
 if(typeof dlg.showModal==='function'){dlg.showModal();load();}});
})();
"""
