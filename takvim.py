#!/usr/bin/env python3
"""YAYIN.md: günlük yayın listesi. GitHub kendisi çalıştırır; elle ya da görevlerde çalıştırılmaz."""
import json, pathlib, subprocess, datetime as d
from zoneinfo import ZoneInfo
Z = ZoneInfo("Europe/Istanbul"); K = pathlib.Path(__file__).parent; simdi = d.datetime.now(Z)
GUN = "Pazartesi Salı Çarşamba Perşembe Cuma Cumartesi Pazar".split()
AY = "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split()
ilk, t = {}, None
for s in subprocess.run(["git", "log", "--reverse", "--diff-filter=A", "--name-only", "--format=@%ct", "--", "haberler"], cwd=K, capture_output=True, text=True).stdout.splitlines():
    if s.startswith("@"): t = d.datetime.fromtimestamp(int(s[1:]), Z)
    elif s: ilk.setdefault(s, t)
gizli = {}
for y in ilk:
    p = K / y
    if p.is_file():
        b = json.loads(p.read_text())
        if b.get('yama') and (b.get('gizle') or b.get('goster')): gizli[b['slug']] = bool(b.get('gizle'))
gunler = {}
for y, eklendi in ilk.items():
    p = K / y
    if not p.is_file(): continue
    try: a = json.loads(p.read_text())
    except ValueError: continue
    if a.get("yama") or not a.get("baslik") or gizli.get(a.get("slug")): continue
    saat = eklendi + d.timedelta(minutes=10)
    try: saat = max(saat, d.datetime.fromisoformat(a["tarih"]).replace(tzinfo=Z))
    except (KeyError, ValueError, TypeError): pass
    gunler.setdefault(saat.date(), []).append((saat, a["baslik"].replace("|", "-"), a.get("slug", "")))
o = ["# Gençlik Gazetesi yayın listesi", "", "Yeniden eskiye son 7 gün. Saatler yaklaşıktır, haber siteye 10-15 dakika oynayabilir. ⏳ işareti, haberin hazır olduğunu ve saatini beklediğini gösterir.", ""]
for g in sorted((g for g in gunler if g > simdi.date() - d.timedelta(days=7)), reverse=True):
    L = sorted(gunler[g], reverse=True)
    o += [f"## {g.day} {AY[g.month-1]} {GUN[g.weekday()]} ({len(L)} haber)", "", "| Saat | Haber |", "|---|---|"]
    o += [f"| {s:%H.%M} | " + (f"⏳ {b}" if s > simdi else f"[{b}](https://www.genclikgazetesi.com/{u}/)") + " |" for s, b, u in L] + [""]
o += ["## Her gün yeni haber ne zaman gelir?", "", "| Saat | Ne gelir? |", "|---|---|",
      "| 07, 09, 12, 15, 18, 20, 22 dolayı | Günlük haberler, her seferinde en çok 2 |", "| 10.30 dolayı | Kim kimdir, yalnızca senin seçtiğin isim varsa |",
      "| 16.30 dolayı | Kült film ya da dosya |", "| 07-23 arası, iki saatte bir | Son dakika kontrolü, önemli gelişme varsa |", "",
      "Uygun konu yoksa o saatte haber girilmez.", ""]
(K / "YAYIN.md").write_text("\n".join(o))
