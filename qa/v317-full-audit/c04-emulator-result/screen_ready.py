import sys
import xml.etree.ElementTree as ET

def ready(filename):
    nodes = list(ET.parse(filename).iter("node"))
    labels = [(n.get("text") or "", n.get("content-desc") or "") for n in nodes]
    if any("Oyun dosyaları yükleniyor" in t or "Ana üs hazırlanıyor" in t for pair in labels for t in pair):
        return False
    actions = ("Misafir olarak oyna", "Google ile giriş", "Şifremi unuttum", "Hesap oluştur")
    return any(n.get("clickable") == "true" and any(a in t for t in pair for a in actions)
               for n, pair in zip(nodes, labels))

if __name__ == "__main__":
    raise SystemExit(0 if ready(sys.argv[1]) else 1)
