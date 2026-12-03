"""หน้าซีซันโดเนทของแอดมิน (/season) — รายจ่ายของเซิฟ · เป้าซีซัน · จุดตัดขั้นสมาชิก · ทบซีซันหน้า

เห็นได้เฉพาะคนแก้ร้าน (WEB_EDITOR_IDS / แอดมิน) — คนอื่นเด้งกลับหน้าแรก
ไฟล์นี้สร้างแค่ HTML/CSS/JS · การคิดเลขอยู่ใน season.py · ข้อมูลมาจาก backend ใน bot.py (season_state)

สิ่งที่ Pie ทำได้บนหน้านี้ (T-213):
- เพิ่ม/ลบ/แก้ ชื่อ-ยอด-สี ของรายจ่ายแต่ละรายการ ไม่จำกัดจำนวน
- ติดป้ายรายจ่ายว่า "ทุกเดือน" หรือ "ครั้งเดียวจบ" · เพิ่มรายจ่ายจรกลางซีซันได้
- ตั้งความยาวซีซันเอง (กี่เดือนก็ได้) แล้วเป้าซีซันคิดใหม่ให้ทันที
- แก้จุดตัดขั้นสมาชิกทั้ง 4 ขั้น ต่อซีซัน
- เปิดซีซันใหม่ / ปิดซีซัน (ส่วนเกินกลายเป็นยอดทบของซีซันหน้า)
- บันทึกว่าออเดอร์ไหนคืนเงินไปแล้ว (Stripe คืนเงินเอง ระบบมองไม่เห็น)
"""
import html

import season
import web_site
from web_ui import notices, shell, win

COLOR_NAMES = {"c0": "เขียวมิ้นต์", "c1": "ชมพู", "c2": "เหลือง", "c3": "ม่วง", "c4": "ส้ม", "c5": "แดง",
               "c6": "เขียว"}


def baht(satang) -> str:
    satang = int(satang or 0)
    return f"฿{satang // 100:,}" if satang % 100 == 0 else f"฿{satang / 100:,.2f}"


def _num(satang) -> str:
    """ค่าที่ใส่ในช่องกรอก (บาท ไม่มีสัญลักษณ์)"""
    satang = int(satang or 0)
    return f"{satang // 100}" if satang % 100 == 0 else f"{satang / 100:.2f}"


SCSS = """
.smain{display:grid;gap:20px;min-width:0}
.spanel .wc{padding:18px 20px}
.sbar{height:34px;display:flex;border:2px solid #000;background:var(--card2);overflow:hidden;box-shadow:4px 4px 0 rgba(0,0,0,.5)}
.sbar span{display:block;height:100%;border-right:2px solid rgba(0,0,0,.45);min-width:2px}
.sbar span:last-child{border-right:0}
.swrap{position:relative;margin:14px 0 8px}
.smark{position:absolute;top:-6px;bottom:-6px;width:4px;background:#fff;box-shadow:0 0 0 2px #000;z-index:2}
.smark b{position:absolute;left:50%;top:-24px;transform:translateX(-50%);white-space:nowrap;font:19px/22px var(--f-px);
background:var(--gold);color:#000;border:2px solid #000;padding:0 6px}
.sfill{position:absolute;inset:2px auto 2px 2px;background:repeating-linear-gradient(135deg,rgba(255,255,255,.22) 0 8px,
transparent 8px 16px);pointer-events:none;z-index:1}
.skeys{display:flex;flex-wrap:wrap;gap:6px 14px;margin:10px 0 0;padding:0;list-style:none;font-size:13.5px}
.skeys li{display:flex;align-items:center;gap:6px}
.skeys i{width:14px;height:14px;border:2px solid #000;display:block}
.snum{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:16px 0 0}
.snum div{background:var(--card2);border:2px solid var(--line2);padding:10px 12px}
.snum small{display:block;color:var(--dim);font-size:12.5px}
.snum b{font:30px/1.1 var(--f-px);font-weight:400;color:var(--teal2);word-break:break-all}
.snum.warn b{color:var(--gold)}
.sform{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px}
.sform .fld input,.sform .fld select,.sform .fld textarea{width:100%;box-sizing:border-box}
.scut{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:12px;margin:4px 0 0}
.stab{width:100%;border-collapse:collapse;font-size:14px}
.stab th,.stab td{padding:8px 6px;text-align:left;border-bottom:2px solid var(--line)}
.stab th{font-size:12.5px;color:var(--dim);text-transform:uppercase;letter-spacing:.04em}
.stab td.r,.stab th.r{text-align:right;white-space:nowrap}
.stab input,.stab select{width:100%;box-sizing:border-box}
.stab .w1{width:34%}
.stab .w2{width:15%}
.stab .w3{width:16%}
.stab .w4{width:14%}
.stab .ops{display:flex;gap:4px;justify-content:flex-end;flex-wrap:wrap}
.stab .ops button{height:30px;padding:0 9px;border:2px solid #000;background:var(--card2);color:var(--ink);cursor:pointer;
font-size:13px;font-family:inherit}
.stab .ops button:hover{filter:brightness(1.25)}
.stab .ops button.del{background:#F0453F;color:#2a0505}
.stab tr.off{opacity:.55}
.sdot{display:inline-block;width:14px;height:14px;border:2px solid #000;vertical-align:-2px}
.srow{display:flex;gap:10px;align-items:flex-end;flex-wrap:wrap;margin:12px 0 0}
.srow .fld{flex:1 1 150px}
.shist{font-size:13.5px}
.snote{margin:12px 0 0;padding:10px 12px;background:var(--card2);border-left:4px solid var(--teal);font-size:13.5px;
color:var(--muted)}
.snote b{color:var(--ink)}
.sid{color:var(--muted);font-size:11.5px;letter-spacing:.2px}
.sok{color:#45E856;font-size:14px;margin:10px 0 0;min-height:20px}
.serr{color:var(--bad);font-size:14px;margin:10px 0 0;min-height:20px}
@media (max-width:640px){.stab .w1,.stab .w2,.stab .w3,.stab .w4{width:auto}.stab,.stab th,.stab td{font-size:13px}}
"""

SJS = r"""
(()=>{
const S=JSON.parse(document.getElementById('state').textContent),D=S.season||{};
const $=(s,el=document)=>el.querySelector(s);const $$=(s,el=document)=>[...el.querySelectorAll(s)];
const B=v=>'฿'+(Math.round(v)/100).toLocaleString('th-TH',{maximumFractionDigits:2});
const post=async(body)=>{try{
 const r=await fetch('/api/admin/season',{method:'POST',credentials:'same-origin',
  headers:{'Content-Type':'application/json','X-CSRF-Token':S.csrf},body:JSON.stringify(body)});
 let d={};try{d=await r.json();}catch(e){}if(r.status===401)location.reload();return{ok:r.ok&&d.ok,d};
 }catch(e){return{ok:false,d:{error:'ต่อไม่ติดหรือเว็บกำลังรีสตาร์ท รีเฟรชหน้าแล้วลองใหม่'}};}};
const say=(el,msg,bad)=>{if(!el)return;el.textContent=msg||'';el.className=bad?'serr':'sok';};
const run=async(msg,what,fn)=>{try{await fn();}catch(e){
 say(msg,what+' — หน้าเว็บมีปัญหา รีเฟรชแล้วลองใหม่ (ถ้ายังไม่ได้ ส่งบรรทัดนี้ให้ Claude: '
  +((e&&e.message)||e)+')',1);}};
const satang=(v)=>{const n=parseFloat(String(v==null?'':v).replace(/,/g,''));return isFinite(n)&&n>0?Math.round(n*100):0;};

// ---- เป้าซีซันคิดใหม่ทันทีตอนพิมพ์ (ยังไม่บันทึก)
function recalc(){
 const box=$('#sTarget');if(!box)return;
 const months=Math.max(1,parseInt($('#fMonths')?.value||'0',10)||0);
 const feePct=parseFloat($('#fFee')?.value||'0')||0;
 let monthly=0,once=0;
 (D.costs||[]).forEach(c=>{if(!c.active)return;if(c.every_month)monthly+=c.amount;else once+=c.amount;});
 const base=monthly*months+once,fee=Math.ceil(base*feePct/100);
 box.textContent=B(base+fee);
 const sub=$('#sTargetSub');
 if(sub)sub.textContent=B(monthly)+' x '+months+' เดือน + '+B(once)+' ครั้งเดียว + ค่าธรรมเนียม '+B(fee);
}
$$('#fMonths,#fFee').forEach(el=>el.addEventListener('input',recalc));
recalc();

// ---- ตั้งค่าซีซัน
const setForm=$('#sSet');
if(setForm)setForm.addEventListener('submit',(ev)=>{ev.preventDefault();
 const f=setForm.elements,msg=$('#sSetMsg');
 run(msg,'บันทึกไม่สำเร็จ',async()=>{
  const body={action:'save',season_id:(D.season||{}).id,name:f.name.value,months:f.months.value,
   fee:f.fee.value,carry_in:f.carry_in.value,note:f.note?f.note.value:''};
  for(let i=1;i<=4;i++)body['tier'+i]=f['tier'+i].value;
  say(msg,'กำลังบันทึก…');const{ok,d}=await post(body);
  if(ok)location.reload();else say(msg,d.error||'บันทึกไม่สำเร็จ',1);});});

// ---- รายจ่าย: เพิ่ม / แก้ / ลบ / เลื่อน
const addForm=$('#sAdd');
if(addForm)addForm.addEventListener('submit',(ev)=>{ev.preventDefault();
 const f=addForm.elements,msg=$('#sAddMsg');
 run(msg,'เพิ่มไม่สำเร็จ',async()=>{
  if(!f.label.value.trim()){say(msg,'ใส่ชื่อรายการก่อน',1);return;}
  say(msg,'กำลังเพิ่ม…');
  const{ok,d}=await post({action:'cost-add',season_id:(D.season||{}).id,label:f.label.value,
   amount:f.amount.value,every_month:f.every_month.value,color:f.color.value,
   note:f.note?f.note.value:''});
  if(ok)location.reload();else say(msg,d.error||'เพิ่มไม่สำเร็จ',1);});});

$$('#sCosts tr[data-id]').forEach(tr=>{
 const id=tr.dataset.id,f=(n)=>$('[name="'+n+'"]',tr);
 const send=async(action,extra)=>{const msg=$('#sCostMsg');
  await run(msg,'บันทึกไม่สำเร็จ',async()=>{
  say(msg,'กำลังบันทึก…');
  const body={action:action,id:id};
  if(action==='cost-save')Object.assign(body,{label:f('label').value,amount:f('amount').value,
   every_month:f('every_month').value,color:f('color').value,note:f('note')?f('note').value:'',
   active:f('active').checked?'1':'0'});
  Object.assign(body,extra||{});
  const{ok,d}=await post(body);if(ok)location.reload();else say(msg,d.error||'บันทึกไม่สำเร็จ',1);});};
 $$('button[data-act]',tr).forEach(b=>b.addEventListener('click',()=>{
  const act=b.dataset.act;
  if(act==='cost-delete'&&!confirm('ลบรายจ่าย "'+(f('label').value||'')+'" ออกจากซีซันนี้?'))return;
  send(act);}));
});

// ---- บันทึกคืนเงิน
const rfForm=$('#sRefund');
if(rfForm)rfForm.addEventListener('submit',async(ev)=>{ev.preventDefault();
 const f=rfForm.elements,msg=$('#sRefundMsg'),no=f.order.value.trim();
 if(!no){say(msg,'ใส่เลขออเดอร์ก่อน',1);return;}
 if(!confirm('บันทึกว่าออเดอร์ #'+no+' คืนเงินแล้ว?\n\nยอดนี้จะถูกถอนออกจากหลอดและยอดสะสมของคนนั้น '
  +'ขั้นสมาชิกคิดใหม่จากยอดที่เหลือ และแต้มคุกกี้ที่ให้ไปแล้วจะถูกตัดคืน (ติดลบได้)'))return;
 say(msg,'กำลังบันทึก…');const{ok,d}=await post({action:'refund',order:no});
 if(ok){say(msg,'บันทึกแล้ว'+(d.cookies?' · ตัดคืน '+d.cookies.toLocaleString()+' คุกกี้':'')
  +(d.tier_down?' · ขั้นลดลง':''));setTimeout(()=>location.reload(),1800);}
 else say(msg,d.error||'บันทึกไม่สำเร็จ',1);});

// ---- เปิด / ปิดซีซัน
const opForm=$('#sOpen');
if(opForm)opForm.addEventListener('submit',async(ev)=>{ev.preventDefault();
 const f=opForm.elements,msg=$('#sOpenMsg');
 if(D.season&&!confirm('เปิดซีซันใหม่? ซีซัน "'+D.season.name+'" จะถูกปิด '
  +'และส่วนเกินของมันจะกลายเป็นยอดทบของซีซันใหม่'))return;
 say(msg,'กำลังเปิด…');
 const{ok,d}=await post({action:'open',name:f.name.value,months:f.months.value,fee:f.fee.value});
 if(ok)location.reload();else say(msg,d.error||'เปิดไม่สำเร็จ',1);});

const closeBtn=$('#sClose');
if(closeBtn)closeBtn.addEventListener('click',async()=>{
 if(!confirm('ปิดซีซันนี้? ส่วนเกินจะกลายเป็นยอดทบของซีซันหน้า (ยอดของแต่ละคนยังเก็บไว้ดูย้อนหลังได้)'))return;
 const msg=$('#sOpenMsg');say(msg,'กำลังปิด…');
 const{ok,d}=await post({action:'close',season_id:(D.season||{}).id});
 if(ok)location.reload();else say(msg,d.error||'ปิดไม่สำเร็จ',1);});

// ---- ยอดโดเนทก่อนมีระบบซีซัน (รถ / ของ / โอนตรง) — ไม่ผูกกับซีซันที่เปิดอยู่
const legForm=$('#sLeg');
if(legForm)legForm.addEventListener('submit',async(ev)=>{ev.preventDefault();
 const f=legForm.elements,msg=$('#sLegMsg');
 const who=String(f.who.value||'').replace(/[<@!>]/g,'').trim();
 if(!/^[0-9]{17,20}$/.test(who)){say(msg,'ใส่เลขไอดี Discord 17-20 หลัก',1);return;}
 if(!/^-?[0-9]+(\.[0-9]{1,2})?$/.test(String(f.amount.value||'').replace(/,/g,'').trim())
  ||parseFloat(String(f.amount.value||'').replace(/,/g,''))===0){say(msg,'ใส่ยอดเป็นบาท ติดลบได้ แต่ไม่เป็น 0',1);return;}
 say(msg,'กำลังบันทึก…');
 const{ok,d}=await post({action:'legacy-add',who:who,amount:f.amount.value,
  source:f.source.value,note:f.note.value});
 if(ok)location.reload();else say(msg,d.error||'บันทึกไม่สำเร็จ',1);});

$$('.sLegDel').forEach(btn=>btn.addEventListener('click',async()=>{
 if(!confirm('ลบยอดนี้? ขั้นตั้งต้นของคนนั้นจะคิดใหม่จากยอดที่เหลือ'))return;
 const msg=$('#sLegMsg');say(msg,'กำลังลบ…');
 const{ok,d}=await post({action:'legacy-delete',id:btn.dataset.id});
 if(ok)location.reload();else say(msg,d.error||'ลบไม่สำเร็จ',1);}));
})();
"""


def _bar(st: dict, e) -> str:
    """หลอดซีซัน: ช่วงสีตามรายจ่าย + ขีดบอกว่าเงินวิ่งมาถึงไหน"""
    segs = st.get("segments") or []
    bar = st.get("bar") or {}
    if not segs:
        return ("<p class='snote'>ยังไม่ได้ใส่รายจ่าย — หลอดจะขึ้นเมื่อมีรายจ่ายอย่างน้อย 1 รายการ "
                "เงินที่เข้ามาก่อนหน้านั้นถือเป็นยอดทบไว้ก่อน</p>")
    cells = "".join(f"<span class='{e(s['color'])}' style='width:{max(0.4, float(s['pct'])):.2f}%' "
                    f"title='{e(s['label'])} {baht(s['amount'])}'></span>" for s in segs)
    pct = min(100.0, float(bar.get("pct") or 0))
    mark = (f"<span class='smark' style='left:{pct:.2f}%'><b>{pct:.0f}%</b></span>" if pct > 0 else "")
    fill = f"<span class='sfill' style='width:calc({pct:.2f}% - 4px)'></span>" if pct > 0 else ""
    keys = "".join(f"<li><i class='{e(s['color'])}'></i>{e(s['label'])} "
                   f"<b>{baht(s['amount'])}</b></li>" for s in segs)
    return (f"<div class='swrap'><div class='sbar'>{cells}</div>{fill}{mark}</div>"
            f"<ul class='skeys'>{keys}</ul>")


def _numbers(st: dict) -> str:
    t, bar, totals = st.get("target") or {}, st.get("bar") or {}, st.get("totals") or {}
    carry_in, carry_out = st["season"]["carry_in"], bar.get("carry_out") or 0
    cells = [("เป้าซีซันนี้", baht(t.get("total")), "รายจ่ายทั้งซีซัน + ค่าธรรมเนียม", ""),
             ("เข้ามาแล้ว", baht(bar.get("have")), f"{bar.get('pct') or 0:g}% ของเป้า", ""),
             ("ยังขาด", baht(bar.get("left")), "ถึงจะครบเป้าซีซันนี้", ""),
             ("ผู้เล่นจ่ายรวม", baht(totals.get("paid")), f"{totals.get('people') or 0} คน ในซีซันนี้", "")]
    if carry_in:
        cells.append(("ทบมาจากซีซันก่อน", baht(carry_in), "นับรวมในหลอดแล้ว", ""))
    if carry_out:
        cells.append(("ทบซีซันหน้า", baht(carry_out), "ส่วนที่เกินเป้า ไม่หายไปไหน", "warn"))
    out = []
    for label, value, sub, cls in cells:
        out.append(f"<div class='{cls}'><small>{html.escape(label)}</small><b>{html.escape(value)}</b>"
                   f"<small>{html.escape(sub)}</small></div>")
    return "<div class='snum'>" + "".join(out) + "</div>"


def _tier_counts(st: dict, e) -> str:
    counts = st.get("tier_counts") or {}
    tiers = st.get("tiers") or list(season.DEFAULT_TIERS)
    rows = []
    for i, t in enumerate(season.TIERS):
        n = int(counts.get(str(t["tier"]), 0) or 0)
        rows.append(f"<li><i class='c{i + 1}'></i>{e(t['emoji'])} {e(t['name'])} "
                    f"(ตั้งแต่ {baht(tiers[i])}) <b>{n} คน</b></li>")
    none = int(counts.get("0", 0) or 0)
    if none:
        rows.append(f"<li><i class='c0'></i>ยังไม่ถึงขั้น 1 <b>{none} คน</b></li>")
    return "<ul class='skeys'>" + "".join(rows) + "</ul>"


def _cost_rows(st: dict, e) -> str:
    costs, months = st.get("costs") or [], st["season"]["months"]
    if not costs:
        return ("<tr><td colspan='6' style='color:var(--dim)'>ยังไม่มีรายจ่าย — ใส่รายการแรกด้านล่าง "
                "(เช่น ค่าเช่าเซิฟ ค่าโดเมน ค่าบอท)</td></tr>")
    opts = lambda cur: "".join(  # noqa: E731
        f"<option value='{k}'{' selected' if k == cur else ''}>{e(v)}</option>" for k, v in COLOR_NAMES.items())
    out = []
    for i, c in enumerate(costs):
        total = c["amount"] * months if c["every_month"] else c["amount"]
        out.append(
            f"<tr data-id='{c['id']}' class='{'' if c['active'] else 'off'}'>"
            f"<td class='w1'><input name='label' value='{e(c['label'])}' maxlength='{season.LABEL_MAX}' "
            f"aria-label='ชื่อรายจ่าย'></td>"
            f"<td class='w2'><input name='amount' value='{_num(c['amount'])}' inputmode='decimal' "
            f"aria-label='ยอด (บาท)'></td>"
            f"<td class='w3'><select name='every_month' aria-label='จ่ายบ่อยแค่ไหน'>"
            f"<option value='1'{' selected' if c['every_month'] else ''}>ทุกเดือน</option>"
            f"<option value='0'{'' if c['every_month'] else ' selected'}>ครั้งเดียวจบ</option></select></td>"
            f"<td class='w4'><select name='color' aria-label='สีในหลอด'>{opts(c['color'])}</select></td>"
            f"<td class='r'><span class='sdot {e(c['color'])}'></span> {baht(total)}</td>"
            f"<td class='r'><div class='ops'>"
            f"<input type='checkbox' name='active'{' checked' if c['active'] else ''} "
            f"title='ติ๊กออก = ไม่นับรายการนี้ในหลอด' aria-label='นับรายการนี้ในหลอด'>"
            + (f"<button type='button' data-act='cost-up' title='เลื่อนขึ้น' aria-label='เลื่อนขึ้น'>↑</button>"
               if i else "")
            + (f"<button type='button' data-act='cost-down' title='เลื่อนลง' aria-label='เลื่อนลง'>↓</button>"
               if i < len(costs) - 1 else "")
            + f"<button type='button' data-act='cost-save'>บันทึก</button>"
              f"<button type='button' class='del' data-act='cost-delete' title='ลบรายการนี้' "
              f"aria-label='ลบรายการนี้'>ลบ</button></div></td></tr>")
    return "".join(out)


def _history(st: dict, e) -> str:
    rows = [s for s in (st.get("seasons") or []) if s["status"] != "open"]
    if not rows:
        return ""
    out = []
    for s in rows:
        out.append(f"<tr><td>{e(s['name'])}</td><td class='r'>{s['months']} เดือน</td>"
                   f"<td class='r'>{baht(s['target'])}</td><td class='r'>{baht(s['net'])}</td>"
                   f"<td class='r'>{s['pct']:g}%</td><td class='r'>{s['people']} คน</td>"
                   f"<td class='r'>{baht(s['carry_out'])}</td></tr>")
    return win("ซีซันที่ผ่านมา",
               "<table class='stab shist'><thead><tr><th>ซีซัน</th><th class='r'>ยาว</th><th class='r'>เป้า</th>"
               "<th class='r'>เข้าเซิฟ</th><th class='r'>ถึงเป้า</th><th class='r'>คนช่วย</th>"
               "<th class='r'>ทบซีซันหน้า</th></tr></thead><tbody>" + "".join(out) + "</tbody></table>",
               "spanel")


def _founder(fd: dict, e) -> str:
    """ยอดโดเนทก่อนมีระบบซีซัน -> ขั้นตั้งต้น + ป้ายผู้ก่อตั้ง (T-228)

    หน้านี้เป็นหน้าแอดมิน ยอดรายคนจึงโชว์ได้ · API สาธารณะไม่มีค่าพวกนี้
    """
    if not fd:
        return ""
    sm = fd.get("summary") or {}
    badge = fd.get("badge") or "ผู้ก่อตั้ง"
    board = fd.get("board") or []
    head = (f"<div class='snum'><div><small>คนที่โดเนทมาก่อน</small><b>{sm.get('people', 0)} คน</b></div>"
            f"<div><small>ยอดรวมทั้งหมด</small><b>{baht(sm.get('total'))}</b></div>"
            f"<div><small>ผ่านเว็บ</small><b>{baht(sm.get('web'))}</b></div>"
            f"<div><small>กรอกเอง (รถ/ของ/โอนตรง)</small><b>{baht(sm.get('manual'))}</b></div></div>")
    if board:
        rows = "".join(
            f"<tr><td>{e(str(r.get('who') or r['discord_id']))}"
            f"<br><small class='sid'>{r['discord_id']}</small></td>"
            f"<td class='r'>{baht(r['web'])}</td>"
            f"<td class='r'>{baht(r['manual'])}</td><td class='r'><b>{baht(r['total'])}</b></td>"
            f"<td>{e(r['emoji'])} {e(r['name'])}</td></tr>" for r in board)
        table = ("<table class='stab shist'><thead><tr><th>ใคร</th><th class='r'>ผ่านเว็บ</th>"
                 "<th class='r'>กรอกเอง</th><th class='r'>ยอดรวม</th><th>ขั้นตั้งต้น</th></tr></thead>"
                 "<tbody>" + rows + "</tbody></table>")
    else:
        table = ("<p class='snote'>ยังไม่มียอดก่อนมีระบบซีซันเลย — ออเดอร์ที่จ่ายผ่านเว็บทุกใบ"
                 "ถูกนับเข้าซีซันไปแล้ว และยังไม่มีใครถูกกรอกยอดรถ/ของเข้ามา</p>")
    opts = "".join(f"<option value='{e(x['key'])}'>{e(x['name'])}</option>"
                   for x in (fd.get("sources") or []))
    form = ("<h3 style='margin:18px 0 6px;font-size:15px'>เพิ่มยอดที่ไม่ได้จ่ายผ่านเว็บ</h3>"
            "<form id='sLeg' class='srow'>"
            "<label class='fld'>ไอดี Discord<input name='who' inputmode='numeric' "
            "placeholder='เลขไอดี 17-20 หลัก'><small>คลิกขวาที่ชื่อในดิส &gt; Copy User ID</small></label>"
            "<label class='fld'>ยอด (บาท)<input name='amount' inputmode='text' placeholder='เช่น 1500'>"
            "<small>ใส่ลบนำเพื่อหักออก เช่น -500</small></label>"
            f"<label class='fld'>ที่มา<select name='source'>{opts}</select></label>"
            "<label class='fld'>หมายเหตุ<input name='note' maxlength='200' placeholder='เช่น รถกระบะ 1 คัน'>"
            "</label>"
            "<button class='btn' type='submit'>บันทึกยอด</button></form>"
            "<p id='sLegMsg' class='sok' role='status'></p>")
    rows2 = fd.get("rows") or []
    if rows2:
        trs = "".join(
            f"<tr><td>{e(str(r.get('who') or r['discord_id']))}"
            f"<br><small class='sid'>{r['discord_id']}</small></td>"
            f"<td class='r'>{baht(r['satang'])}</td>"
            f"<td>{e(r['source_name'])}</td><td>{e(r['note'])}</td>"
            f"<td class='r'><button class='btn alt sLegDel' type='button' "
            f"data-id='{r['id']}'>ลบ</button></td></tr>" for r in rows2)
        form += ("<h3 style='margin:18px 0 6px;font-size:15px'>ยอดที่กรอกไว้</h3>"
                 "<table class='stab' id='sLegRows'><thead><tr><th>ใคร</th><th class='r'>ยอด</th>"
                 "<th>ที่มา</th><th>หมายเหตุ</th><th class='r'>จัดการ</th></tr></thead><tbody>"
                 + trs + "</tbody></table>")
    note = (f"<p class='snote'>ยอดนี้ให้<b>ขั้นตั้งต้น + ป้าย \u201c{e(badge)}\u201d</b> เท่านั้น "
            "<b>ไม่เข้าหลอดเป้าของซีซันใหม่</b> เพราะหลอดนับแต่เงินที่เข้าในซีซันนั้นจริงๆ · "
            "\u201cผ่านเว็บ\u201d คิดจากออเดอร์ที่จ่ายแล้วแต่ยังไม่ถูกนับเข้าซีซันไหน "
            "จึงนับซ้ำกับซีซันที่กำลังวิ่งไม่ได้ · โดเนทที่จ่ายเป็นรถ/ของ/โอนตรง ระบบไม่มีข้อมูล "
            "ต้องกรอกเองที่นี่ · นับเฉพาะออเดอร์ที่<b>จ่ายก่อนซีซันแรกเริ่ม</b> เงินช่วงรอยต่อระหว่างซีซันไม่กลายเป็นผู้ก่อตั้ง · คืนเงินออเดอร์ยุคก่อนซีซัน ระบบมองไม่เห็น — กรอกยอดติดลบที่ฟอร์มข้างบนเพื่อหักออก</p>")
    return win("ยอดโดเนทก่อนมีระบบซีซัน (" + badge + ")", head + table + form + note, "spanel")


def render_season(st: dict, meta: dict, user: dict = None, csrf: str = "", login: bool = False,
                  notice: str = "", nonce: str = "", founder: dict = None) -> str:
    """st = backend.season_state() · หน้านี้เปิดได้เฉพาะคนแก้ร้าน (web_catalog กันไว้แล้ว)"""
    e = html.escape
    site = meta.get("site") or web_site.load("")
    meta = dict(meta, site=site)
    s = st.get("season")
    d = st.get("defaults") or {}
    main = []

    if s is None:
        main.append(win("ยังไม่ได้เปิดซีซัน",
                        "<p>ซีซันคือรอบการเก็บค่าใช้จ่ายของเซิฟ 1 รอบ (Pie ตั้งเองว่ากี่เดือน) "
                        "ยอดโดเนทที่เข้ามาจะนับเข้าซีซันที่กำลังวิ่งอยู่ ถ้ายังไม่เปิดซีซัน "
                        "เงินที่เข้ามาจะยังไม่ถูกนับเข้าหลอดหรือขั้นสมาชิก</p>"
                        "<form id='sOpen' class='sform'>"
                        "<label class='fld'>ชื่อซีซัน<input name='name' maxlength='60' placeholder='เช่น ซีซัน 1'>"
                        "</label>"
                        f"<label class='fld'>ยาวกี่เดือน<input name='months' type='number' min='1' max='24' "
                        f"value='{int(d.get('months') or 3)}'></label>"
                        "<label class='fld'>ค่าธรรมเนียม (%)<input name='fee' inputmode='decimal' value='2'>"
                        "<small>ที่ Stripe หักจากทุกยอด</small></label>"
                        "<div class='fld w'><button class='btn' type='submit'>เปิดซีซัน</button>"
                        "<p id='sOpenMsg' class='sok' role='status'></p></div></form>", "spanel"))
        fnd = _founder(founder, e)
        if fnd:
            main.append(fnd)
        state = {"csrf": csrf, "season": st}
        # editor=False: หน้านี้เป็นตัวแก้ของตัวเอง ไม่ต้องเอาแถบแก้หน้าเว็บของหน้าร้านมาซ้อน
        return shell(active="season", title="ซีซันโดเนท · " + (meta.get("title") or "Cookie Shop"), user=user,
                     meta=meta, login=login, editor=False, main="".join(main), rail="", cats=[], state=state,
                     page_js=SJS, nonce=nonce, notice_html=notices(meta, notice), extra_css=SCSS)

    tiers = st.get("tiers") or list(season.DEFAULT_TIERS)
    t = st.get("target") or {}

    # ---- หลอด + ตัวเลขสรุป
    main.append(win(f"{e(s['name'])} · {s['months']} เดือน",
                    _bar(st, e) + _numbers(st)
                    + "<h3 style='margin:18px 0 0;font-size:15px'>คนที่ช่วยซีซันนี้</h3>"
                    + _tier_counts(st, e)
                    + "<p class='snote'>หลอดนับ<b>เงินที่เข้าเซิฟจริง</b> (หลังค่าธรรมเนียม) · "
                      "ขั้นสมาชิกนับ<b>ยอดที่ผู้เล่นจ่าย</b> ก่อนหัก · "
                      "แต้มคุกกี้ที่ผู้เล่นมีอยู่ไม่ถูกนับเข้าขั้น</p>", "spanel"))

    # ---- รายจ่าย
    summary = (f"<p class='snote'>รายเดือนรวม <b>{baht(t.get('monthly'))}</b> x {s['months']} เดือน = "
               f"<b>{baht(t.get('monthly_total'))}</b> · ครั้งเดียวจบ <b>{baht(t.get('once'))}</b> · "
               f"ค่าธรรมเนียม {(t.get('fee_bps') or 0) / 100:g}% <b>{baht(t.get('fee'))}</b> "
               f"→ เป้าซีซัน <b>{baht(t.get('total'))}</b></p>")
    opts_new = "".join(f"<option value='{k}'>{e(v)}</option>" for k, v in COLOR_NAMES.items())
    main.append(win("รายจ่ายของเซิฟ",
                    "<table class='stab' id='sCosts'><thead><tr><th>รายการ</th><th>ยอด (บาท)</th>"
                    "<th>จ่ายบ่อยแค่ไหน</th><th>สีในหลอด</th><th class='r'>รวมทั้งซีซัน</th>"
                    "<th class='r'>จัดการ</th></tr></thead><tbody>"
                    + _cost_rows(st, e) + "</tbody></table>"
                    + "<p id='sCostMsg' class='sok' role='status'></p>" + summary
                    + "<h3 style='margin:18px 0 6px;font-size:15px'>เพิ่มรายจ่าย</h3>"
                      "<form id='sAdd' class='srow'>"
                      "<label class='fld'>รายการ<input name='label' maxlength='60' "
                      "placeholder='เช่น ค่าเช่าเซิฟ'></label>"
                      "<label class='fld'>ยอด (บาท)<input name='amount' inputmode='decimal' placeholder='เช่น 1500'>"
                      "</label>"
                      "<label class='fld'>จ่ายบ่อยแค่ไหน<select name='every_month'>"
                      "<option value='1'>ทุกเดือน</option><option value='0'>ครั้งเดียวจบ</option></select></label>"
                      f"<label class='fld'>สีในหลอด<select name='color'>{opts_new}</select></label>"
                      "<button class='btn' type='submit'>เพิ่ม</button></form>"
                      "<p id='sAddMsg' class='sok' role='status'></p>"
                      "<p class='snote'>เพิ่มรายจ่ายจรกลางซีซันได้ตลอด ติดป้าย \"ครั้งเดียวจบ\" "
                      "แล้วเป้าซีซันจะขยับเอง · ติ๊กออกที่ช่องท้ายแถว = เอาออกจากหลอดโดยไม่ต้องลบ</p>", "spanel"))

    # ---- ตั้งค่าซีซัน + จุดตัดขั้น
    cuts = "".join(
        f"<label class='fld'>{e(tt['emoji'])} {e(tt['name'])}<input name='tier{i + 1}' inputmode='decimal' "
        f"value='{_num(tiers[i])}'></label>" for i, tt in enumerate(season.TIERS))
    main.append(win("ตั้งค่าซีซัน",
                    "<form id='sSet'><div class='sform'>"
                    f"<label class='fld'>ชื่อซีซัน<input name='name' maxlength='60' value='{e(s['name'])}'></label>"
                    f"<label class='fld'>ยาวกี่เดือน<input id='fMonths' name='months' type='number' min='1' "
                    f"max='24' value='{s['months']}'><small>เป้าคิดใหม่ตามนี้</small></label>"
                    f"<label class='fld'>ค่าธรรมเนียม (%)<input id='fFee' name='fee' inputmode='decimal' "
                    f"value='{s['fee_bps'] / 100:g}'><small>Stripe หักจากทุกยอด</small></label>"
                    f"<label class='fld'>ทบมาจากซีซันก่อน (บาท)<input name='carry_in' inputmode='decimal' "
                    f"value='{_num(s['carry_in'])}'></label>"
                    f"<label class='fld w'>หมายเหตุ (เห็นแค่แอดมิน)<input name='note' maxlength='200' "
                    f"value='{e(s['note'])}'></label></div>"
                    "<h3 style='margin:16px 0 6px;font-size:15px'>จุดตัดขั้นสมาชิก (บาทที่จ่ายรวมทั้งซีซัน)</h3>"
                    f"<div class='scut'>{cuts}</div>"
                    "<div class='snum'><div><small>เป้าซีซันที่คิดได้</small>"
                    f"<b id='sTarget'>{baht(t.get('total'))}</b><small id='sTargetSub'></small></div></div>"
                    "<div class='acts' style='padding:14px 0 0'>"
                    "<button class='btn' type='submit'>บันทึกค่าซีซัน</button></div>"
                    "<p id='sSetMsg' class='sok' role='status'></p>"
                    "<p class='snote'>ขั้นต้องเรียงจากถูกไปแพง · "
                    "ได้ขั้นแล้วอยู่ถึงจบซีซัน ไม่ลดกลางทาง · ขั้นรีเซ็ตเมื่อเปิดซีซันใหม่</p></form>", "spanel"))

    # ---- คืนเงิน
    main.append(win("บันทึกคืนเงิน",
                    "<p>Stripe คืนเงินที่หน้า Stripe ของ Pie เอง ระบบนี้มองไม่เห็น → "
                    "คืนเงินแล้วมาบันทึกที่นี่ ไม่งั้นหลอดกับขั้นสมาชิกจะค้างยอดที่ไม่ได้เงินจริง</p>"
                    "<form id='sRefund' class='srow'>"
                    "<label class='fld'>เลขออเดอร์ Donate<input name='order' inputmode='numeric' "
                    "placeholder='เช่น 42'><small>เลขจากห้อง Donate ในดิส</small></label>"
                    "<button class='btn danger' type='submit'>บันทึกคืนเงิน</button></form>"
                    "<p id='sRefundMsg' class='sok' role='status'></p>"
                    "<p class='snote'>บันทึกแล้วจะเกิด 3 อย่าง: ถอนยอดออกจากหลอดและยอดสะสมของคนนั้น · "
                    "<b>คิดขั้นใหม่จากยอดที่เหลือ (ขั้นลดลงได้)</b> · ตัดแต้มคุกกี้ที่ให้ไปจากออเดอร์นั้นคืน "
                    "(ติดลบได้ หนี้ติดตัวไปจนโดเนทรอบหน้า) · ของในเกมที่ส่งไปแล้วไม่ถูกยึดคืน</p>"
                    "<p class='snote'>ออเดอร์ที่จ่ายมา<b>ก่อนมีระบบซีซัน</b> หรือจ่ายตอนที่ยังไม่ได้เปิดซีซัน "
                    "จะขึ้นว่า \"ไม่ได้ถูกนับเข้าซีซันไหน\" — ตัดแต้มคืนให้เองที่นี่ไม่ได้ "
                    "ต้องใช้คำสั่งแอดมินในดิสหักแต้มเอง</p>", "spanel"))

    # ---- เปิด/ปิดซีซัน
    main.append(win("เปิดซีซันใหม่ / ปิดซีซันนี้",
                    "<form id='sOpen' class='sform'>"
                    "<label class='fld'>ชื่อซีซันใหม่<input name='name' maxlength='60' placeholder='เช่น ซีซัน 2'>"
                    "</label>"
                    f"<label class='fld'>ยาวกี่เดือน<input name='months' type='number' min='1' max='24' "
                    f"value='{s['months']}'></label>"
                    f"<label class='fld'>ค่าธรรมเนียม (%)<input name='fee' inputmode='decimal' "
                    f"value='{s['fee_bps'] / 100:g}'></label>"
                    "<div class='fld w'><div class='acts' style='padding:0;justify-content:flex-start'>"
                    "<button class='btn' type='submit'>เปิดซีซันใหม่</button>"
                    "<button class='btn alt' id='sClose' type='button'>ปิดซีซันนี้ไว้ก่อน</button></div>"
                    "<p id='sOpenMsg' class='sok' role='status'></p></div></form>"
                    "<p class='snote'>เปิดซีซันใหม่ = ปิดซีซันนี้ให้เลย แล้ว<b>ส่วนเกินทบไปเป็นยอดเริ่มต้น</b>"
                    "ของซีซันใหม่ · รายจ่ายของซีซันใหม่เริ่มจากศูนย์ (ใส่ใหม่หรือก๊อปตัวเลขเดิมมาใส่) · "
                    "ยอดของแต่ละคนในซีซันเก่ายังเก็บไว้ดูย้อนหลังได้</p>", "spanel"))

    fnd = _founder(founder, e)
    if fnd:
        main.append(fnd)

    hist = _history(st, e)
    if hist:
        main.append(hist)

    state = {"csrf": csrf, "season": st}
    return shell(active="season", title=f"{s['name']} · ซีซันโดเนท", user=user, meta=meta, login=login,
                 editor=False, main="".join(main), rail="", cats=[], state=state, page_js=SJS, nonce=nonce,
                 notice_html=notices(meta, notice), extra_css=SCSS)
