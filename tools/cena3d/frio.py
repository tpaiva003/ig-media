#!/usr/bin/env python3
"""Folhas para o espectador frio, antes de renderizar: python3 frio.py pasta cena1 cena2 ...
Um fotograma por segundo, com nomes neutros (video1.jpg, ...), para não dar pistas."""
import sys,subprocess,tempfile,pathlib,re
from PIL import Image
H=pathlib.Path(__file__).resolve().parent;d=pathlib.Path(sys.argv[1]);d.mkdir(parents=True,exist_ok=True)
for n,c in enumerate(sys.argv[2:],1):
    dur=float(re.search(r'\bD=([\d.]+)',(H/f'cenas/{c}.js').read_text())[1]);ts=[i+.5 for i in range(int(dur))]
    t=pathlib.Path(tempfile.mkdtemp());subprocess.run([sys.executable,str(H/'render.py'),c,str(t),'--frames',','.join(map(str,ts))],check=True)
    f=sorted(t.glob('*.jpg'));S=Image.new('RGB',(6*306,((len(f)+5)//6)*540),'white')
    for i,x in enumerate(f):S.paste(Image.open(x).resize((300,533)),(i%6*306,i//6*540))
    S.save(d/f'video{n}.jpg',quality=88);print(d/f'video{n}.jpg',c)
