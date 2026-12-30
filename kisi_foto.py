#!/usr/bin/env python3
"""Kim Kimdir kapakları: foto-istek.json'daki kişilerin serbest lisanslı fotoğrafını Wikimedia Commons'tan alır,
yatay kapağa çevirir (gorseller/AD.jpg) ve künyesini gorseller/kunye.json'a yazar. GitHub'da kendiliğinden çalışır.
foto-istek.json: [{"ad": "fritz-lang", "dosya": ["Fritz Lang (1969).jpg", "..."]}]  İlk uygun aday kullanılır.
Hazır olan ad yeniden indirilmez; başka fotoğraf için ada -2 ekle."""
import io, json, pathlib, re, html, time, urllib.parse, urllib.request
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw, ImageOps
K = pathlib.Path(__file__).parent; G = K / "gorseller"; W, H = 1280, 800
UA = {"User-Agent": "GenclikGazetesiKapak/1.0 (https://www.genclikgazetesi.com)"}
def al(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: return r.read()
def duz(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()
def bilgi(ad):
    q = urllib.parse.urlencode({"action": "query", "format": "json", "titles": "File:" + ad, "prop": "imageinfo|categories", "cllimit": "max",
        "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 1600, "redirects": 1})
    s = next(iter(json.loads(al("https://commons.wikimedia.org/w/api.php?" + q))["query"]["pages"].values()))
    b = (s.get("imageinfo") or [None])[0]
    if b: b["uyari"] = [c["title"] for c in s.get("categories", []) if UYARI.search(c["title"])]
    return b
# Commons'ta telif durumu tartışmalı, silinmesi istenen ya da izni eksik dosya alınmaz (30 Aralık 2026).
UYARI = re.compile(r"disputed copyright|deletion request|speedy deletion|copyright violation|missing permission|without (a )?(source|licen[sc]e)|no (source|licen[sc]e|permission)|needing copyright|possibly unfree|license review needed", re.I)
def serbest(l): return bool(re.match(r"(public domain|pd\b|cc0|cc by(-sa)? \d)", l.lower())) 
# Sercan'ın 29 Aralık 2026'da tek tek onayladığı, "adını yazma şartıyla" (Attribution) lisanslı dosyalar. Genel kural değişmedi.
ONAYLI = {"Kenan Yıldız in the international match (March 2025) (cropped).jpg"}
def kapak(im):
    im = ImageOps.exif_transpose(im).convert("RGB")
    if im.width / im.height >= 1.25: return ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(.5, .3))
    f = im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
    b = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(.5, .3)).filter(ImageFilter.GaussianBlur(45))
    b = ImageEnhance.Brightness(b).enhance(.7); m = Image.new("L", f.size, 255); d = ImageDraw.Draw(m)
    for x in range(40):
        for y in (x, f.width - 1 - x): d.line((y, 0, y, H), fill=255 * x // 40)
    if im.height < H: f = f.filter(ImageFilter.UnsharpMask(radius=1.6, percent=90, threshold=2))  # küçük fotoğraf büyütülünce yumuşamasın
    b.paste(f, ((W - f.width) // 2, 0), m); return b
def main():
    kp = G / "kunye.json"; kunye = json.loads(kp.read_text("utf-8")) if kp.is_file() else {}
    for i in json.loads((K / "foto-istek.json").read_text("utf-8")):
        ad = i["ad"]
        if not re.fullmatch(r"[a-z0-9-]{3,80}", ad) or (G / f"{ad}.jpg").exists(): continue
        neden = []
        for dosya in i["dosya"]:
            try:
                b = bilgi(dosya); time.sleep(1)
                if not b: neden.append(f"{dosya}: bulunamadı"); continue
                if b["uyari"]: neden.append(f"{dosya}: Commons'ta telif uyarısı var ({'; '.join(b['uyari'])})"); continue
                x = {k: duz(str(v.get("value"))) for k, v in b.get("extmetadata", {}).items()}
                lis = x.get("LicenseShortName", "")
                if not (serbest(lis) or (dosya in ONAYLI and lis == "Attribution")): neden.append(f"{dosya}: lisans uygun değil ({lis})"); continue
                if b["mime"] not in ("image/jpeg", "image/png") or b["height"] < 350: neden.append(f"{dosya}: küçük ya da biçimi uygun değil"); continue
                kapak(Image.open(io.BytesIO(al(b.get("thumburl") or b["url"])))).save(G / f"{ad}.jpg", quality=90, optimize=True)
                kunye[ad] = {"dosya": dosya, "sahibi": x.get("Artist", "")[:200], "lisans": lis, "tarih": x.get("DateTimeOriginal", "")[:60],
                    "aciklama": x.get("ImageDescription", "")[:300], "boyut": [b["width"], b["height"]], "sayfa": b["descriptionurl"], "kosul": x.get("UsageTerms", "")[:300], "kaynak": x.get("Credit", "")[:300], "uyari_denetimi": "temiz", "atlanan": neden}
                break
            except Exception as e: neden.append(f"{dosya}: {type(e).__name__} {e}"[:200])
        else: kunye[ad] = {"hata": neden}
    kp.write_text(json.dumps(kunye, ensure_ascii=False, indent=1) + "\n", "utf-8")
if __name__ == "__main__": main()
