import re
import sys
import unicodedata
from xml.etree import ElementTree as ET

raw = list(ET.parse(sys.argv[1]).iter("node"))

def normalized(text):
    return "".join(c for c in unicodedata.normalize("NFKD", text.casefold().replace("ı", "i")) if not unicodedata.combining(c))

nodes = []
for node in raw:
    label = normalized(" ".join((node.get("text", ""), node.get("content-desc", ""))))
    points = list(map(int, re.findall(r"\d+", node.get("bounds", ""))))
    if len(points) == 4 and points[2] > points[0] and points[3] > points[1]:
        nodes.append((label.strip(), points, node.get("clickable") == "true"))
text = " ".join(label for label, _, _ in nodes)
if any(x in text for x in ("oyun acilamadi", "oyun dosyalari yukleniyor", "ana us hazirlaniyor")):
    sys.exit(1)
kind = sys.argv[2]
if kind == "home":
    sys.exit(0 if "desteler" in text and ("arena" in text or "gunluk gorevler" in text)
             and "sifremi unuttum" not in text else 1)
term = "misafir olarak oyna" if kind == "guest" else "atla"
choices = [p for label, p, click in nodes if click and (label.startswith(term) if kind == "guest"
           else label.split()[:1] == [term] or label.endswith(" atla"))]
if not choices:
    sys.exit(1)
x, y, r, b = min(choices, key=lambda p: (p[2] - p[0]) * (p[3] - p[1]))
print((x + r) // 2, (y + b) // 2)

