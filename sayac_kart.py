#!/usr/bin/env python3
"""Geri sayım kartı (1080x1350): python3 sayac_kart.py cikti.png [YYYY-AA-GG]  (tarih verilmezse bugün, Türkiye saati)"""
import json, sys, pathlib, subprocess, datetime as z
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(__file__).parent; W, H, K = 1080, 1350, 60
yol = lambda s: subprocess.run(["fc-match", "-f", "%{file}", s], capture_output=True, text=True).stdout
Y = {1: yol("Inter:style=ExtraBold"), 0: yol("Inter:style=Medium")}
F = lambda b, k=0: ImageFont.truetype(Y[k], b)
bugun = z.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else (z.datetime.now(z.timezone.utc) + z.timedelta(hours=3)).date()
AY = "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split()
KISA = {"yariyil": "Karne günü", "yaz-tatili": "Okullar kapanıyor", "ales": "ALES"}
s = [(KISA.get(x["id"], x["ad"]), z.date.fromisoformat(x["tarih"])) for x in json.loads((D / "araclar.json").read_text("utf-8"))["sayac"]]
s = sorted([(a, t, (t - bugun).days) for a, t in s if t > bugun], key=lambda x: x[1])[:12]
im = Image.new("RGB", (W, H), "white"); c = ImageDraw.Draw(im)
l = Image.open(D / "gorseller/kart-logo.png").convert("RGBA"); l = l.resize((int(l.width * 84 / l.height), 84), Image.LANCZOS); im.paste(l, (K, 52), l)
c.text((W - K, 94), f"{bugun.day} {AY[bugun.month-1]} {bugun.year}", font=F(28), fill="#555555", anchor="rm")
c.text((K, 172), "Kaç gün kaldı?", font=F(92, 1), fill="#111111", anchor="lt")
c.text((K, 276), "Sınavlar, tatiller ve bayramlar", font=F(36), fill="#555555", anchor="lt")
b, ust, alt = 18, 344, H - 104; g = (W - 2 * K - 2 * b) / 3; sat = -(-len(s) // 3); h = (alt - ust - (sat - 1) * b) / sat
for i, (ad, t, n) in enumerate(s):
    x, y = K + (i % 3) * (g + b), ust + (i // 3) * (h + b); r = i == 0
    c.rounded_rectangle((x, y, x + g, y + h), 22, fill="#b00000" if r else "#f3f3f3")
    boy = 32
    while c.textlength(ad, font=F(boy, 1)) > g - 40: boy -= 1
    o = x + g / 2; ana, yan = ("white", "#ffd9d9") if r else ("#111111", "#555555")
    c.text((o, y + 38), ad, font=F(boy, 1), fill=ana, anchor="mm")
    c.text((o, y + h / 2 + 2), str(n), font=F(92, 1), fill="white" if r else "#b00000", anchor="mm")
    c.text((o, y + h - 32), f"gün · {t.day} {AY[t.month-1]}", font=F(25), fill=yan, anchor="mm")
c.text((K, H - 56), "Her gün güncel hâli:", font=F(28), fill="#555555", anchor="lm")
c.text((W - K, H - 56), "genclikgazetesi.com/kac-gun-kaldi", font=F(30, 1), fill="#b00000", anchor="rm")
im.save(sys.argv[1]); print([(a, n) for a, _, n in s])
