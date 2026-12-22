#!/usr/bin/env python3
"""Haber dosyasını denetler ve liste.json'a ekler: python3 ekle.py ID [ID...]"""
import json, re, sys, pathlib
K = pathlib.Path(__file__).parent
KAT = "gundem politika ekonomi dunya spor magazin teknoloji saglik yasam egitim kultur-sanat otomotiv yerel".split()
def denetle(i):
    h = []
    if not re.fullmatch(r"\d{4}-\d\d-\d\d-[a-z0-9-]{3,100}", i): h.append("ID biçimi yanlış")
    a = json.loads((K / "haberler" / f"{i}.json").read_text("utf-8"))
    g = a.get("gorsel") or {}
    def gorsel_ok(): return bool(g.get("sondakika") or (g.get("alt") and g.get("aciklama") and (g.get("dosya") or g.get("pexels"))))
    if a.get("yama"):
        oz = a.get("ozet")
        if not a.get("slug") or not (gorsel_ok() if g else oz): h.append("yama için slug ve görsel ya da özet gerekli")
        if oz and not 170 <= len(oz) <= 330: h.append(f"giriş metni {len(oz)} karakter (170-330)")
        return h
    for k in ("baslik", "slug", "ozet", "kategori", "icerik"):
        if not isinstance(a.get(k), str) or not a[k].strip(): return [f"eksik alan: {k}"]
    if len(a["baslik"]) > 70: h.append(f"başlık {len(a['baslik'])} karakter (en çok 70)")
    if not 170 <= len(a["ozet"]) <= 330: h.append(f"giriş metni {len(a['ozet'])} karakter (170-330)")
    if a["kategori"] not in KAT: h.append("kategori yok")
    if not re.fullmatch(r"[a-z0-9-]{5,80}", a["slug"]): h.append("slug biçimi yanlış")
    n = len(re.sub(r"<[^>]+>|\[[^\]]+\]", " ", a["icerik"]).split())
    # 22 Aralık 2026 öncesi/ilk gün haberleri eski uzunlukta güncellenebilir.
    alt = 220 if i < "2026-12-23" or "Son dakika" in (a.get("etiketler") or []) else 430
    if n < alt: h.append(f"metin {n} kelime (en az {alt})")
    if re.search(r"<(script|iframe|img|style)\b", a["icerik"], re.I): h.append("izin verilmeyen etiket")
    ic = re.findall(r'<a href="https://www\.genclikgazetesi\.com/[a-z0-9-]{5,90}/">', a["icerik"])
    if len(ic) != len(re.findall(r"<a\b", a["icerik"], re.I)): h.append("yalnızca sitedeki haberlere bağlantı verilebilir")
    if len(ic) > 4: h.append("site içi bağlantı en çok 4")
    if "tarih" in a and not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d", a["tarih"]): h.append("tarih biçimi yanlış")
    if not gorsel_ok(): h.append("görsel bilgisi eksik")
    for d in K.glob("haberler/*.json"):
        b = json.loads(d.read_text("utf-8"))
        if d.stem != i and not b.get("yama") and b.get("slug") == a["slug"]: h.append(f"slug kullanılmış: {d.stem}")
    return h
ids = sys.argv[1:] or sys.exit("Kullanım: python3 ekle.py ID")
hata = {i: h for i in ids if (h := denetle(i))}
if hata: sys.exit("HATA " + json.dumps(hata, ensure_ascii=False, indent=1))
# Başlıkta düz kesme/tırnak paylaşım bağlantılarında &#8217; gibi kod olarak görünüyordu; tipografik hâle çevrilir.
for i in ids:
    f = K / "haberler" / f"{i}.json"; a = json.loads(f.read_text("utf-8")); b = a.get("baslik")
    if b and ("'" in b or '"' in b):
        a["baslik"] = re.sub(r'"([^"]*)"', "“\\1”", b).replace("'", "’")
        f.write_text(json.dumps(a, ensure_ascii=False, indent=1) + "\n", "utf-8")
p = K / "liste.json"; L = json.loads(p.read_text("utf-8"))
for i in ids:
    e = next((x for x in L if x["id"] == i), None)
    v = e["surum"] + 1 if e else 1
    if e: L.remove(e)          # güncellenen haber sona taşınır (site son 200 kaydı okur)
    L.append({"id": i, "surum": v}); print("eklendi", i, "sürüm", v)
p.write_text("[\n" + ",\n".join(json.dumps(x) for x in L) + "\n]\n", "utf-8")
