#!/usr/bin/env python3
"""Fabrique pixel-gaming.html : la salle + tous les jeux dans un seul fichier.

1. Modifier la salle dans sources/salle.html, ou un jeu dans sources/<jeu>.html
2. Pour un nouveau jeu : le poser dans sources/ et mettre son nom dans "fichier" (liste JEUX de salle.html)
3. Lancer : python3 assembler.py
"""
import base64, gzip, pathlib, re

ici = pathlib.Path(__file__).parent
src = ici / "sources"
salle = (src / "salle.html").read_text(encoding="utf-8")

blocs = []
for nom in dict.fromkeys(re.findall(r'fichier:"([\w.-]+\.html)"', salle)):
    f = src / nom
    if not f.exists():
        print(f"!! {nom} absent de sources/ : sa borne ouvrira un fichier à part")
        continue
    z = base64.b64encode(gzip.compress(f.read_bytes(), 9, mtime=0)).decode()
    blocs.append(f'<script type="application/octet-stream" id="jeu:{nom}">{z}</script>')
    print(f"{nom:24} {f.stat().st_size//1024:5} Ko -> {len(z)//1024:4} Ko")

# avant le code de la salle, pour que les jeux soient déjà là quand il démarre
i = salle.index("<body")
i = salle.index(">", i) + 1
page = salle[:i] + "\n<!-- JEUX INTÉGRÉS (compressés, ouverts seulement au lancement) -->\n" + "\n".join(blocs) + "\n" + salle[i:]
(ici / "pixel-gaming.html").write_text(page, encoding="utf-8")
print(f"pixel-gaming.html : {len(page.encode())//1024} Ko")
