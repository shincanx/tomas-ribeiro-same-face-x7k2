import os

TEXT = """TOMÁS RIBEIRO, 44, ex-Lisbon tram driver, now cartographer. Paste FACE/STYLE/LIGHT verbatim; slots only change.
FACE: Tomás Ribeiro, 44, salt-and-pepper tight curls, broad nose, thick lightly-joined brows, 3-day stubble, comma vitiligo patch, left cheek below eye, gold incisor only in crooked half-smile.
STYLE: watercolour-ink editorial, dark-brown ink, transparent washes, only #C96F2E #2E5E63 #E8DCC3 #7A2E2E.
LIGHT: 4300K golden-hour backlight, rear-right, soft frontal fill, warm rim on curls.
TEMPLATE: FACE+STYLE+LIGHT+[scene][wardrobe][prop][pose][background]
NEGATIVE: face swap, beautify, symmetry fix, extra gold teeth, smooth skin, neon, photo, 3D, off-palette.
1 dawn tram depot|oilskin coat|brass route key|checking brakes|arched shed, tram 28
2 noon map room|rolled linen shirt|dividers on chart|leaning half-smile|parchment maps, teal shutters
3 dusk rooftop|wool scarf|folded map|pointing to Tagus|Lisbon roofs, oxblood sky
QC reject on any FAIL: comma patch shape/place left cheek; one gold incisor, crooked smile; curls+joined brows; rear-right rim, 4300K; colours in 4 hexes; ink/wash not photo; age 44, stubble, broad nose.
"""

basename = "entry" + ".txt"
os.environ.setdefault("MAKEFUN_OUTPUT_DIR", os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], basename), "w", encoding="utf-8") as f:
    f.write(TEXT)
