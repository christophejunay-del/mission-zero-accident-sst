from pathlib import Path
import sys
import qrcode

if len(sys.argv) != 2 or not sys.argv[1].startswith(('https://','http://')):
    raise SystemExit('Usage: python generate_qr.py "https://adresse-publique-du-jeu/"')
url=sys.argv[1]
img=qrcode.make(url)
out=Path('qr-code-mission-zero-accident.png')
img.save(out)
print(out.resolve())
