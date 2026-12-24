"""แท็บ Tier อาวุธประชิด (/updates?v=tier) — ไอคอนเรียงแถว S A B C D กดดูรายละเอียด

ข้อมูลอยู่ใน weapons.json (สร้างจากแผนอาวุธของเซิร์ฟ) ไม่มีอัตราดรอปในไฟล์นั้นเลย ห้ามใส่
รูปไอคอนรวมเป็นแผ่นเดียว assets/web/weapons.png ช่องละ 32px แถวละ 32 ช่อง
"""
import json
from pathlib import Path

DATA = Path(__file__).with_name("weapons.json")
_cache = {"at": 0, "data": None}
MATS = json.loads(Path(__file__).with_name("mats.json").read_text(encoding="utf-8"))  # ชื่อของ → ช่องใน mats.png


def load() -> dict:
    at = DATA.stat().st_mtime
    if _cache["data"] is None or _cache["at"] != at:
        _cache.update(at=at, data=json.loads(DATA.read_text(encoding="utf-8")))
    return _cache["data"]


def names() -> dict:
    """ชื่ออาวุธ (อังกฤษหรือไทย) → ข้อมูลอาวุธ · ชื่อซ้ำ = ตัวที่แรงกว่า"""
    if _cache.get("names_at") != DATA.stat().st_mtime:
        out = {}
        for d in sorted(load()["items"], key=lambda d: d["h"]):
            out[d["e"].lower()] = out[d["n"].lower()] = d
        _cache.update(names=out, names_at=_cache["at"])
    return _cache["names"]


CREDIT = ("ไอคอนเป็นของผู้สร้างเกม Project Zomboid (The Indie Stone) และผู้ทำม็อด: Brita's Weapon Pack, Bushcraft Gear, "
          "Legendary Tactical Weapons, Final Fantasy 7 Weapons Pack, Kenshi Blacksmithing, More Traits, Luxury Collection 1993, "
          "Coryerdon, The Only Cure+, Legendary Utility Loot, The Workshop, HavenFall, Estate 39 · ใช้เพื่อบอกข้อมูลผู้เล่นเท่านั้น")

# ช่องติ๊ก ใช้ร่วมกับตารางในหน้าแพตช์
TICK = """.wptk{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 14px 0 11px;border:2px solid var(--line2);border-radius:999px;
background:var(--card);color:var(--ink);font:600 14px var(--f-ui);cursor:pointer;white-space:nowrap}
.wptk:hover,.wptk:has(:checked){border-color:var(--teal)}
.wptk input,.wpbar .wptk input{flex:none;width:19px;height:19px;min-width:0;margin:0;padding:0;accent-color:var(--teal);cursor:pointer}
.mats{list-style:none;margin:0!important;padding:0!important;display:grid;gap:3px}
.mats li{display:flex;align-items:center;gap:7px;line-height:1.35}.mats li::before{content:"-";color:var(--dim)}
.mats i{flex:none;width:24px;height:24px;background:url(/a/mats.png) no-repeat;background-size:768px auto;background-position:var(--p);image-rendering:pixelated}
.mats b{color:var(--teal2)}
"""

WCSS = """
.wpbar{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px;align-items:center}
.wpbar button,.wpbar select,.wpbar input{height:38px;padding:0 14px;border-radius:999px;border:2px solid var(--line2);
background:var(--card);color:var(--ink);font:600 14px var(--f-ui);cursor:pointer;white-space:nowrap}
.wpbar input{flex:1;min-width:170px;cursor:text;font-weight:400}
.wpbar button:hover,.wpbar select:hover{border-color:var(--teal)}
.wpbar button[aria-pressed=true]{background:var(--ink);color:var(--page);border-color:var(--ink)}
""" + TICK + """.wpgrid{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:18px;align-items:start}
.wprow{display:grid;grid-template-columns:58px minmax(0,1fr);margin:0 0 10px;border:2px solid var(--line2);background:var(--card)}
.wpt{display:grid;place-content:center;text-align:center;color:#1A1613;font:700 28px/1 var(--f-ui)}
.wpt small{font:600 12px/1.5 var(--f-ui)}
.t-S{background:#F2A0B8}.t-A{background:#F2D58A}.t-B{background:#B8E6A0}.t-C{background:#9ED8F2}.t-D{background:#C9C2B8}
.wpi{display:flex;flex-wrap:wrap;gap:6px;padding:8px;margin:0;list-style:none}
.wpi button{position:relative;width:48px;height:48px;padding:6px;border:2px solid var(--line);background:var(--tile,#26211d);cursor:pointer}
.wpi button:hover{border-color:var(--teal)}
.wpi button[aria-pressed=true]{border-color:var(--teal);box-shadow:0 0 0 2px var(--teal)}
.wps{display:block;width:32px;height:32px;background:url(/a/weapons.png) no-repeat;image-rendering:pixelated}
.wps.none{background:none;color:#bbb;text-align:center;font:700 18px/32px var(--f-ui)}
.wpi em{position:absolute;right:-3px;bottom:-3px;width:14px;height:14px;border:2px solid #1A1613;border-radius:50%}
.s-craft{background:#5BC46B}.s-drop{background:#8B63FF}.s-both{background:linear-gradient(90deg,#5BC46B 50%,#8B63FF 50%)}
.wpkey{display:flex;flex-wrap:wrap;gap:6px 16px;margin:0 0 12px;color:var(--muted);font-size:14px}
.wpkey i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:6px;vertical-align:-1px}
.wpside,.wpside:hover{position:sticky;top:84px;transform:none!important;rotate:none!important;translate:none!important}
.wpbig{display:grid;place-items:center;height:112px;background:var(--tile,#26211d);margin:0 0 12px}
.wpcredit{margin:18px 0 0;color:var(--muted);font-size:13px;line-height:1.6}
.wpbig .wps{transform:scale(2.5)}
.wpside h3{margin:0;font-size:20px;line-height:1.35}
.wpside p{margin:4px 0;color:var(--muted);font-size:14px}
.wpside dl{display:grid;grid-template-columns:1fr auto;margin:10px 0;border-top:2px solid var(--line)}
.wpside dt,.wpside dd{margin:0;padding:6px 0;border-bottom:2px solid var(--line)}
.wpside dd{text-align:right;font-weight:700}
.wptag{display:inline-block;padding:2px 12px;border-radius:999px;color:#1A1613;font:700 14px/1.8 var(--f-ui);margin:4px 6px 4px 0}
.wptag.s-drop{color:#fff}
.wpside ul{margin:2px 0 8px;padding-left:20px}
.wptop{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px;margin:0 0 14px}
.wptop button{display:flex;gap:10px;align-items:center;text-align:left;padding:8px 10px;border:2px solid var(--line2);
background:var(--card);color:var(--ink);cursor:pointer;font:600 14.5px/1.3 var(--f-ui)}
.wptop button:hover{border-color:var(--teal)}
.wptop button>span:first-child{background-color:#26211d;flex:none}
.wptop small{display:block;color:var(--muted);font-weight:400}
.wptop h2,.wph{font-size:17px;margin:0 0 8px}
.wpnone{padding:20px;color:var(--muted)}
@media (max-width:900px){.wpgrid{grid-template-columns:minmax(0,1fr)}.wpside{position:static;order:-1}
.wprow{grid-template-columns:44px minmax(0,1fr)}}
"""

WJS = r"""
(()=>{const S=JSON.parse(document.getElementById('state').textContent).weapons,D=S.items,T=S.types;
const $=i=>document.getElementById(i),esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const q=new URLSearchParams(location.search);
let ty=T.some(t=>t[0]===q.get('t'))?q.get('t'):T[0][0],fam='',sort='h',txt='',sel=D.find(d=>d.n===q.get('w'))||null;if(sel)ty=sel.y;const open={};
const sp=(i)=>i<0?"<span class='wps none'>?</span>":`<span class='wps' data-x='${i}'></span>`;
const mats=a=>"<ul class='mats'>"+a.map(x=>{const m=x.match(/^(.*?)(?: ×([\d.]+)| ([\d.]+) ครั้ง)?$/),i=S.mats[m[1].replace(/ \(หรืออย่างอื่น\)$/,'')];return `<li>${i==null?'':`<i data-p='${i}'></i>`}<span>${esc(m[1])}${m[2]?` <b>×${m[2]}</b>`:m[3]?` <b>${m[3]} ครั้ง</b>`:''}</span></li>`}).join('')+'</ul>';
const paint=r=>r.querySelectorAll('[data-x]').forEach(n=>{const i=+n.dataset.x;n.style.backgroundPosition=`-${i%32*32}px -${(i>>5)*32}px`})||r.querySelectorAll('[data-p]').forEach(n=>{const i=+n.dataset.p;n.style.setProperty('--p',`-${i%32*24}px -${(i>>5)*24}px`)});
const SRC={craft:'คราฟต์ได้',drop:'หาดรอป',both:'คราฟต์ได้ + หาดรอป'};
const has=(d,s)=>s==='fix'?!!d.r:d.s===s||d.s==='both',ticks=()=>[...document.querySelectorAll('[data-k]:checked')].map(x=>x.dataset.k);
function pick(d){sel=d;side();document.querySelectorAll('[data-i]').forEach(b=>b.setAttribute('aria-pressed',D[+b.dataset.i]===d));}
function draw(){
 $('wpT').innerHTML=T.map(t=>`<button type='button' data-t='${t[0]}' aria-pressed='${t[0]===ty}'>${esc(t[1])}</button>`).join('');
 const all=D.filter(d=>d.y===ty),fs=[...new Set(all.map(d=>d.f))].sort((a,b)=>a.localeCompare(b,'th'));
 $('wpF').innerHTML="<option value=''>ทุกตระกูล</option>"+fs.map(f=>`<option ${f===fam?'selected':''}>${esc(f)}</option>`).join('');
 document.querySelectorAll('[data-o]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.o===sort));
 const tk=ticks(),L=all.filter(d=>tk.every(k=>has(d,k))&&(!fam||d.f===fam)&&(!txt||(d.n+' '+d.e+' '+d.f).toLowerCase().includes(txt))).sort((a,b)=>b[sort]-a[sort]);
 const tops=all.filter(d=>d.top).sort((a,b)=>b.h-a.h);
 $('wpTop').innerHTML=tops.map(d=>`<button type='button' data-i='${D.indexOf(d)}'>${sp(d.i)}<span>${esc(d.n)}<small>${SRC[d.s]} · แรง ${d.h.toFixed(1)}</small></span></button>`).join('');
 $('wpTopH').hidden=!tops.length;
 const c=k=>all.filter(d=>has(d,k)).length;
 $('wpN').textContent=`${all.length} ชิ้น · คราฟต์ได้ ${c('craft')} · หาดรอป ${c('drop')} · ซ่อมได้ ${c('fix')}${L.length<all.length?' · ตรงกับที่เลือก '+L.length:''}`;
 $('wpM').innerHTML='SABCD'.split('').map(t=>{const g=L.filter(d=>d.t===t);if(!g.length)return'';const mx=open[ty+t]?999:48;
  return `<div class='wprow'><div class='wpt t-${t}'>${t}<small>${g.length}</small></div><ul class='wpi'>`+g.slice(0,mx).map(d=>`<li><button type='button' data-i='${D.indexOf(d)}' title='${esc(d.n)}' aria-label='${esc(d.n)} ${SRC[d.s]}'>${sp(d.i)}<em class='s-${d.s}'></em></button></li>`).join('')+(g.length>mx?`<li><button type='button' style='width:auto;color:#fff' data-m='${t}'>+${g.length-mx}</button></li>`:'')+'</ul></div>'}).join('')||"<p class='wpnone'>ไม่เจออาวุธที่ตรงกับตัวกรอง ลองเอาตัวกรองออกบ้าง</p>";
 paint(document);pick(L.includes(sel)?sel:L[0]||null);}
function side(){const d=sel;if(!d){$('wpD').innerHTML="<p class='wpnone'>กดไอคอนเพื่อดูรายละเอียด</p>";return}
 const craft=d.s!=='drop',drop=d.s!=='craft';
 $('wpD').innerHTML=`<div class='wpbig'>${sp(d.i)}</div><h3>${esc(d.n)}</h3><p>${d.e&&d.e!==d.n?esc(d.e)+' · ':''}${esc(d.f)}${d.v>1?' · มี '+d.v+' แบบ':''}</p>
 <dl><dt>เทียร์</dt><dd>${d.t}</dd><dt>แรงต่อครั้ง (รวมคริ)</dt><dd>${d.h.toFixed(1)}</dd><dt>ความทน</dt><dd>${d.u>=9999?'แทบไม่พัง':'ราว '+d.u.toLocaleString()+' ครั้ง'}</dd><dt>โอกาสติดคริ</dt><dd>${d.c}%</dd><dt>ซ่อมได้</dt><dd>${esc(d.r||'ไม่ได้')}</dd></dl>`
 +(craft?`<span class='wptag s-craft'>คราฟต์ได้</span>${d.k?`<p>สกิล: ${esc(d.k)}</p>`:'<p>ไม่ต้องใช้สกิล</p>'}${d.l?'<p>ต้องเรียนสูตรก่อน</p>':''}${d.m.length?'<p><b>สูตร</b></p>'+mats(d.m):''}${d.o.length?'<p>เครื่องมือ</p>'+mats(d.o):''}`:'')
 +(craft?'':"<p><b>สูตร</b></p><p>คราฟต์ไม่ได้</p>")+(drop?`<div><span class='wptag s-drop'>หาดรอป</span></div><p>${esc(d.w||'หาได้ในแมพ')}</p>`:'');paint($('wpD'));}
document.addEventListener('click',e=>{const b=e.target.closest('[data-t],[data-o],[data-i],[data-m]');if(!b)return;const x=b.dataset;
 if(x.t){ty=x.t;fam='';sel=null;const p=new URLSearchParams(location.search);p.set('t',ty);p.delete('w');history.replaceState(null,'','?'+p)}else if(x.o)sort=x.o;else if(x.m)open[ty+x.m]=1;
 else if(x.i){pick(D[+x.i]);if(innerWidth<=900)$('wpD').scrollIntoView({behavior:'smooth',block:'center'});return}else return;draw()});
document.querySelectorAll('[data-k]').forEach(b=>b.onchange=draw);$('wpF').onchange=e=>{fam=e.target.value;draw()};$('wpQ').oninput=e=>{txt=e.target.value.trim().toLowerCase();draw()};draw();})();
"""


def body() -> str:
    return (
        "<div class='wpbar' id='wpT' role='group' aria-label='ชนิดอาวุธ'></div>"
        "<div class='wpbar'>"
        "<label class='wptk'><input type='checkbox' data-k='craft'>คราฟต์ได้</label>"
        "<label class='wptk'><input type='checkbox' data-k='fix'>ซ่อมได้</label>"
        "<label class='wptk'><input type='checkbox' data-k='drop'>หาดรอปได้</label>"
        "<select id='wpF' aria-label='ตระกูล'></select>"
        "<button type='button' data-o='h'>เรียงตามแรง</button><button type='button' data-o='u'>เรียงตามความทน</button>"
        "<input id='wpQ' type='search' placeholder='ค้นหาชื่ออาวุธ' aria-label='ค้นหาชื่ออาวุธ'></div>"
        "<h2 class='wph' id='wpTopH'>ตัวโหดของชนิดนี้</h2><div class='wptop' id='wpTop'></div>"
        "<div class='wpkey'><span><i class='s-craft'></i>คราฟต์ได้</span><span><i class='s-drop'></i>หาดรอป</span>"
        "<span><i class='s-both'></i>ได้ทั้งสองทาง</span><span id='wpN'></span></div>"
        "<div class='wpgrid'><div id='wpM' aria-live='polite'></div><div class='wpside card wc' id='wpD'></div></div>"
        f"<p class='wpcredit'>{CREDIT}</p>")
