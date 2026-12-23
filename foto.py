#!/usr/bin/env python3
"""Sercan'ın gönderdiği fotoğrafı kapağa hazırlar: python3 foto.py KAYNAK AD [dikey-odak 0-1]"""
import sys, re, pathlib
from PIL import Image, ImageOps
kaynak, ad = sys.argv[1:3]; odak = float(sys.argv[3]) if len(sys.argv) > 3 else .4
if not re.fullmatch(r"[a-z0-9-]{3,100}", ad): sys.exit("ad biçimi yanlış")
im = ImageOps.exif_transpose(Image.open(kaynak)).convert("RGB")
if im.width < 800: sys.exit(f"fotoğraf küçük: {im.size}")
g = max(1200, min(1600, im.width))  # küçük fotoğraf gereksiz büyütülmez
im = ImageOps.fit(im, (g, g * 9 // 16), Image.LANCZOS, centering=(.5, odak))
d = pathlib.Path(__file__).parent / "gorseller"; d.mkdir(exist_ok=True)
im.save(d / f"{ad}.jpg", quality=86, optimize=True, progressive=True)  # konum ve cihaz bilgisi yazılmaz
print(d / f"{ad}.jpg", (d / f"{ad}.jpg").stat().st_size // 1024, "KB")
