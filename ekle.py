#!/usr/bin/env python3
"""Haber dosyasını denetler ve liste.json'a ekler: python3 ekle.py ID [ID...]"""
import json, re, sys, pathlib
K = pathlib.Path(__file__).parent
KAT = "gundem politika ekonomi dunya spor magazin teknoloji saglik yasam egitim kultur-sanat otomotiv yerel kim-kimdir".split()
def denetle(i):
    h = []
    if not re.fullmatch(r"\d{4}-\d\d-\d\d-[a-z0-9-]{3,100}", i): h.append("ID biçimi yanlış")
    a = json.loads((K / "haberler" / f"{i}.json").read_text("utf-8"))
    g = a.get("gorsel") or {}
    def gorsel_ok(): return bool(g.get("sondakika") or (g.get("alt") and g.get("aciklama") and (g.get("dosya") or g.get("pexels") or g.get("pexels_id") or (K / "gorseller" / str(g.get("yerel"))).is_file())))
    if a.get("yama"):
        oz = a.get("ozet")
        if a.get("slug") and bool(a.get("gizle")) != bool(a.get("goster")): return h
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
    if i >= "2026-12-24" and n > 700 and "Son dakika" not in (a.get("etiketler") or []) and not re.match(r"\s*<h2>Kısaca</h2>\s*<ul>", a["icerik"]): h.append("700 kelimeyi aşan yazı Kısaca kutusuyla başlamalı (KURALLAR.md son bölüm)")
    if i >= "2026-12-24" and re.search(r"(^|-)altin(-|da-|i-|$)", a.get("slug") or "") and (a.get("gorsel") or {}).get("dosya") != ["Gold bullion bars.jpg"] and not (a.get("gorsel") or {}).get("yerel"): h.append('altın haberinin görseli yalnız "dosya": ["Gold bullion bars.jpg"], "eski": true olmalı')
    if i >= "2026-12-24" and (a.get("gorsel") or {}).get("pexels"): h.append("pexels aramasıyla görsel seçilmez; KURALLAR.md listesinden pexels_id ya da dosya kullan")
    if i >= "2026-12-24" and a.get("kategori") == "dunya" and ("Son dakika" in (a.get("etiketler") or []) or (a.get("gorsel") or {}).get("sondakika")): h.append("dış haber son dakika olarak verilmez (KURALLAR.md: Yurt dışındaki afet ve kazalar)")
    # Üslup ölçümü: kopuk kısa cümleler reddedilir (KURALLAR.md, "Dil, derinlik ve uzunluk").
    x = re.sub(r"<(table|h2|ul|ol)\b.*?</\1>|\[gg_video[^\]]*\]", " ", a["icerik"], flags=re.S); c = []
    for q in re.findall(r"<p>(.*?)</p>", x, re.S):
        q = re.sub(r"<[^>]+>", "", q)
        if q.startswith("Son güncelleme"): continue
        q = re.sub(r"(?<=\d)\.(?=\d)|(?<=\d)\. (?=[a-zçğıöşü])", "", q)
        c += [len(y.split()) for y in re.split(r"(?<=[.!?])\s+(?=[A-ZÇĞİÖŞÜ\"“])", q) if y.strip()]
    if c and (i >= "2026-12-22-z" or "--uslup" in sys.argv):
        o, kisa, uzun = sum(c) / len(c), sum(v < 9 for v in c) / len(c), sum(v > 19 for v in c) / len(c)
        if o < 14.5 or kisa > .17 or uzun < .15:
            h.append(f"üslup: ortalama cümle {o:.1f} kelime (en az 14,5), kısa cümle %{kisa*100:.0f} (en çok 17), uzun cümle %{uzun*100:.0f} (en az 15); cümleleri bağlayarak yeniden yaz")
    ham = a["icerik"]
    for f in re.findall(r'<img src="https://raw\.githubusercontent\.com/genclikgazetesi/genclik-haber/main/gorseller/([a-z0-9-]+\.jpg)" alt="[^"<>]{10,}" width="\d+" height="\d+" />', ham):
        if not (K / "gorseller" / f).is_file(): h.append(f"yazı içi fotoğraf gorseller/ klasöründe yok: {f}")
    ham = re.sub(r'<img src="https://raw\.githubusercontent\.com/genclikgazetesi/genclik-haber/main/gorseller/[a-z0-9-]+\.jpg" alt="[^"<>]{10,}" width="\d+" height="\d+" />', "", ham)
    if re.search(r"<(script|iframe|img|style)\b", ham, re.I): h.append("izin verilmeyen etiket (yazı içi fotoğraf yalnız gorseller/ klasöründen)")
    ic = re.findall(r'<a href="https://www\.genclikgazetesi\.com/[a-z0-9-]{5,90}/">', a["icerik"])
    if len(ic) != len(re.findall(r"<a\b", a["icerik"], re.I)): h.append("yalnızca sitedeki haberlere bağlantı verilebilir")
    sinir = 10 if {"Kült sinema", "Kimdir"} & set(a.get("etiketler") or []) else 4
    if len(ic) > sinir: h.append(f"site içi bağlantı en çok {sinir}")
    if "tarih" in a and not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d", a["tarih"]): h.append("tarih biçimi yanlış")
    if not gorsel_ok(): h.append("görsel bilgisi eksik")
    if g.get("pexels_id"):
        izin = set(re.findall(r"\b\d{7,9}\b", (K / "KURALLAR.md").read_text("utf-8").split("### Pexels'ten gözle seçilenler")[1]))
        kotu = [v for v in (g["pexels_id"] if isinstance(g["pexels_id"], list) else [g["pexels_id"]]) if str(v) not in izin]
        if kotu: h.append(f"pexels_id listede yok (KURALLAR.md): {kotu}")
    if g.get("pexels") and re.search(r"yangın|kaza|can kaybı|hayatını kaybe|\bölü\b|öldü|deprem|çök(en|tü|me)|patlama|saldırı|cinayet|cenaze|sel felaketi", (a["baslik"] + " " + a["ozet"]).lower()) and a["kategori"] in ("gundem", "yerel", "dunya", "politika"):
        h.append("kaza/afet/ölüm haberinde pexels yasak: adı açık bir Commons dosyası ya da sondakika kullan")
    if g.get("sondakika") is True:
        for d in K.glob(f"haberler/{i[:10]}-*.json"):
            b = json.loads(d.read_text("utf-8"))
            if d.stem != i and not b.get("onay") and (b.get("gorsel") or {}).get("sondakika") is True and "konya" not in d.stem:
                h.append(f"Son Dakika görseli bugün şu haberde de var, önce onun görselini değiştir: {d.stem}")
    # Görsel tekrarı: yeni haberde (ya da kapak yenilenirken) son 30 günün görselleri kullanılmaz. Altın ve kişi fotoğrafları (yerel, Kimdir) hariç.
    adlar = lambda x: {str(v) for a_ in ("dosya", "pexels_id") for v in (x.get(a_) if isinstance(x.get(a_), list) else [x.get(a_)]) if v}
    yeni = i not in (K / "liste.json").read_text("utf-8") or g.get("yenile")
    if yeni and not g.get("yerel") and not g.get("sondakika") and "Kimdir" not in (a.get("etiketler") or []):
        import datetime as dt
        gun = lambda v: dt.date.fromisoformat(v[:10])
        for d in K.glob("haberler/*.json"):
            if d.stem == i or not re.match(r"\d{4}-\d\d-\d\d", d.stem) or abs((gun(d.stem) - gun(i)).days) > (0 if g.get("tekrar") == "zorunlu" else 30): continue
            b = json.loads(d.read_text("utf-8")); bg = b.get("gorsel") or {}
            if b.get("yama") or bg.get("yerel"): continue
            ortak = adlar(g) & adlar(bg)
            if ortak: h.append(f"görsel başka haberde var ({d.stem}): {sorted(ortak)}; farklı görsel seç (KURALLAR.md, TEKRAR YOK)")
    for d in K.glob("haberler/*.json"):
        b = json.loads(d.read_text("utf-8"))
        if d.stem != i and not b.get("yama") and b.get("slug") == a["slug"]: h.append(f"slug kullanılmış: {d.stem}")
    return h
ids = [v for v in sys.argv[1:] if v != "--uslup"] or sys.exit("Kullanım: python3 ekle.py ID")
hata = {i: h for i in ids if (h := denetle(i))}
if hata: sys.exit("HATA " + json.dumps(hata, ensure_ascii=False, indent=1))
# Tablolar: telefonda sütun daralınca sözcük ortadan bölünmesin, yazı sola yaslansın.
def tablo(m):
    rows = re.findall(r"<tr\b.*?</tr>", m[0], re.S); ms = []; ilk = 1
    for r in rows:
        for n, c in enumerate(re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", r, re.S)):
            s = re.sub(r"<[^>]+>|&#?\w+;", "x", c).strip(); w = max(map(len, s.split()), default=1)
            if n == 0: ilk = max(ilk, w); w = max(w, len(s) if len(s) <= 15 else 9)
            ms += [1] * (n + 1 - len(ms)); ms[n] = max(ms[n], w)
    if sum(x * 0.53 + 1.3 for x in ms) > 21: ms[0] = ilk   # telefona sığmıyorsa ilk sütun iki satıra iner
    def satir(r):
        n = -1
        def h(x):
            nonlocal n; n += 1
            return f'<{x[1]} style="min-width:{ms[n] * 0.53 + 1.3:.1f}em;text-align:left;vertical-align:top">'
        return re.sub(r"<(t[hd])\b[^>]*>", h, r[0])
    return re.sub(r"<tr\b.*?</tr>", satir, m[0], flags=re.S)
# Başlıkta düz kesme/tırnak paylaşım bağlantılarında &#8217; gibi kod olarak görünüyordu; tipografik hâle çevrilir.
for i in ids:
    f = K / "haberler" / f"{i}.json"; a = json.loads(f.read_text("utf-8")); b = a.get("baslik")
    yeni = re.sub(r"<table\b.*?</table>", tablo, a.get("icerik") or "", flags=re.S)
    if yeni != (a.get("icerik") or ""):
        a["icerik"] = yeni; f.write_text(json.dumps(a, ensure_ascii=False, indent=1) + "\n", "utf-8")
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
