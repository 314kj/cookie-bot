"""หน้า Tier ปืน (/updates?v=guns): ข้อมูลอยู่ใน guns.json ไม่มีอัตราดรอปในไฟล์นั้นเลย ห้ามใส่

ช่องข้อมูล: n ชื่อ, e ชื่ออังกฤษ, y แบบ, t เทียร์ (เทียบกันในแบบเดียวกัน), h แรงต่อนัด, c ติดคริ %, p เม็ดต่อนัด, r ระยะ, z เสียงดังไกล,
a กระสุน, g/G จุปกติ/จุมากสุด, f นัดต่อนาที (0 = ทีละนัด), m วิธียิง, k น้ำหนัก, d ใช้แม็กกาซีน, w หาได้ที่, s 1 คราฟต์ได้ 2 หาอย่างเดียว, i ช่องรูป
รูปรวมเป็นแผ่นเดียว assets/web/guns.png ช่องละ 64px แถวละ 32 ช่อง
"""
import json
from functools import lru_cache
from pathlib import Path

CREDIT = ("ไอคอนเป็นของผู้สร้างเกม Project Zomboid (The Indie Stone) และผู้ทำม็อด: Brita's Weapon Pack, Fletcher: Archery Overhaul, "
          "Knox Devils MC Pack, Coryerdon · ใช้เพื่อบอกข้อมูลผู้เล่นเท่านั้น")


@lru_cache(maxsize=1)
def load() -> dict:
    return json.loads(Path(__file__).with_name("guns.json").read_text(encoding="utf-8"))
