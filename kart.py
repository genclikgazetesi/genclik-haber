#!/usr/bin/env python3
"""X kartı (1080x1350): python3 kart.py veri.json cikti.png
Çubuk: {"tur":"cubuk","baslik":"","alt":"","satirlar":[["Türkiye",63,"63"],...],"vurgu":"Türkiye","kaynak":""}  (2-7 satır)
Rakam: {"tur":"rakam","baslik":"","rakam":"16","birim":"kişiye 1 kamu çalışanı","aciklama":"","kaynak":""}"""
import json, sys, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(__file__).parent
W, H, K = 1080, 1350, 72
KIRMIZI, SIYAH, GRI, ACIK = "#b00000", "#111111", "#555555", "#c9c9c9"
def yol(kalin):
    for ad in (f"Inter:style={'ExtraBold' if kalin else 'Regular'}", f"DejaVu Sans:style={'Bold' if kalin else 'Book'}"):
        try: p = subprocess.run(["fc-match", "-f", "%{file}", ad], capture_output=True, text=True).stdout
        except OSError: p = ""
        if p and pathlib.Path(p).exists() and any(x in p for x in ("Inter", "DejaVu")): return p
    sys.exit("yazı tipi bulunamadı")
YOL = {k: yol(k) for k in (True, False)}
F = lambda boy, kalin=False: ImageFont.truetype(YOL[kalin], boy)
im = Image.new("RGB", (W, H), "white"); c = ImageDraw.Draw(im)
en = lambda t, f: c.textlength(t, font=f)
def bol(t, f, g):
    s = [""]
    for k in t.split():
        y = (s[-1] + " " + k).strip()
        if en(y, f) <= g: s[-1] = y
        else: s.append(k)
    return s
def yaz(t, boy, y, kalin=False, renk=SIYAH, satir=9, enk=28, ara=1.2):
    while True:
        f = F(boy, kalin); s = bol(t, f, W - 2 * K)
        if len(s) <= satir and all(en(x, f) <= W - 2 * K for x in s): break
        boy -= 2
        if boy < enk: sys.exit(f"metin sığmıyor, kısalt: {t[:60]}")
    for x in s: c.text((K, y), x, font=f, fill=renk); y += int(boy * ara)
    return y
v = json.load(open(sys.argv[1], encoding="utf-8"))
for a in ("baslik", "kaynak"):
    if not v.get(a): sys.exit(f"{a} eksik")
l = Image.open(D / "gorseller/kart-logo.png").convert("RGBA"); l = l.resize((int(l.width * 92 / l.height), 92), Image.LANCZOS); im.paste(l, (K, 70), l)
y = yaz(v["baslik"], 74, 212, True, satir=3, enk=52, ara=1.1)
if v.get("alt"): y = yaz(v["alt"], 32, y + 14, renk=GRI, satir=2)
fk = F(25); ks = bol(v["kaynak"], fk, W - 2 * K)
if len(ks) > 3: sys.exit("kaynak notu uzun")
t = H - 60 - 36 * (len(ks) + 1) - 24; c.rectangle((K, t, W - K, t + 3), fill=SIYAH)
for i, x in enumerate(ks): c.text((K, t + 22 + 36 * i), x, font=fk, fill=GRI)
c.text((K, t + 22 + 36 * len(ks)), "genclikgazetesi.com", font=F(25, True), fill=SIYAH)
if v["tur"] == "cubuk":
    s = v["satirlar"]
    if not 2 <= len(s) <= 7: sys.exit("2-7 satır olmalı")
    if min(x[1] for x in s) < 0 or max(x[1] for x in s) <= 0: sys.exit("çubuk için pozitif sayı gerekir")
    boy = 38
    while max(en(x[0], F(boy, True)) for x in s) > 380: boy -= 1
    if boy < 26: sys.exit("satır adını kısalt")
    x0 = K + int(max(en(x[0], F(boy, True)) for x in s)) + 28
    sag = int(max(en(str(x[2]), F(42, True)) for x in s)) + 24
    ust, adim = y + 30, (t - 30 - y - 30) / len(s); kal = min(58, adim * .55); m = max(x[1] for x in s)
    if W - K - sag - x0 < 220: sys.exit("çubuğa yer kalmadı, adları ya da değerleri kısalt")
    for i, (ad, d, et) in enumerate(s):
        o = ust + adim * (i + .5); r = ad == v.get("vurgu")
        c.text((K, o), ad, font=F(boy, True), fill=KIRMIZI if r else SIYAH, anchor="lm")
        c.rectangle((x0, o - kal / 2, x0 + max(3, (W - K - sag - x0) * d / m), o + kal / 2), fill=KIRMIZI if r else ACIK)
        c.text((W - K, o), str(et), font=F(42, True), fill=KIRMIZI if r else SIYAH, anchor="rm")
elif v["tur"] == "rakam":
    boy = 300
    while en(v["rakam"], F(boy, True)) > W - 2 * K: boy -= 4
    if boy < 90: sys.exit("rakam uzun")
    c.text((K, y + 40), v["rakam"], font=F(boy, True), fill=KIRMIZI, anchor="lt")
    a = c.textbbox((K, y + 40), v["rakam"], font=F(boy, True), anchor="lt")[3]
    a = yaz(v["birim"], 50, a + 40, True, satir=2, enk=36)
    if v.get("aciklama"): a = yaz(v["aciklama"], 34, a + 22, renk=GRI, satir=5, ara=1.4)
    if a > t - 20: sys.exit("metin alta taşıyor, kısalt")
else: sys.exit("tur: cubuk ya da rakam")
im.save(sys.argv[2]); print("hazır", sys.argv[2])
