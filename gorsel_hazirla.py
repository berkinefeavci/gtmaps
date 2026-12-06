#!/usr/bin/env python3
"""UI testi ekranlarını (tools StoreShotsV2UITests çıktısı) siteye küçültüp koyar: img/ekran/<dil>/<ad>.jpg (660 px).
Kullanım: python3 gorsel_hazirla.py <ekran klasörü>"""
import os, sys
from PIL import Image

src = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
for lang in ["tr", "en", "de", "es", "fr"]:
    out = os.path.join(here, "img", "ekran", lang)
    os.makedirs(out, exist_ok=True)
    for name, files in {"surus-gece": ["surus-gece"], "kilit-gece": ["kilit-gece"], "hiz-uyarisi": ["hiz-uyarisi"],
                        "ara-durak": ["ara-durak-harita", "ara-durak"], "premium": ["premium"]}.items():
        f = next((os.path.join(src, lang, x + ".png") for x in files if os.path.exists(os.path.join(src, lang, x + ".png"))), None)
        if not f:
            print("eksik:", lang, name); continue
        im = Image.open(f).convert("RGB")
        im = im.resize((660, round(660 * im.height / im.width)), Image.LANCZOS)
        im.save(os.path.join(out, name + ".jpg"), quality=82, optimize=True)
print("tamam")
