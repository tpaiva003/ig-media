#!/bin/bash
# Tudo de um reel: bash tools/real/tudo.sh RA-012g pasta_clips pasta_saida  (monta, mistura, prova de origem, folhas para ver)
set -e; i=$1; c=$2; o=$3; cd "$(dirname "$0")/../.."; mkdir -p $o/_$i
python3 tools/variedade.py leitura tools/guioes/$i.json || echo 'AVISO: há planos sem tempo para ler'
python3 tools/real/montar.py tools/guioes/$i.json $c $o/_$i/img.mp4
python3 tools/som_real/misturar.py tools/som_real/receitas/$i.json $o/_$i/img.mp4 $o/$i.mp4
python3 - $i $o <<'P'
import json,sys
sys.path.insert(0,'tools');import selo
i,o=sys.argv[1:];v=f'{o}/{i}.mp4';h=selo.sha(v);m=selo.imagem(v)
for x in('ficha','imagem'):
    d=json.load(open(f'{o}/_{i}/img.{x}.json'));d['sha256']=h;d['imagem']=m
    if x=='ficha':d['composicao']=json.load(open(f'tools/guioes/{i}.json')).get('modelo',d['composicao'])
    json.dump(d,open(f'{o}/{i}.{x}.json','w'),ensure_ascii=False,indent=1)
print(h,m,selo.duracoes(v),selo.som(v),selo.som_real(v,h),selo.origem_imagem(v,h))
P
ffmpeg -nostdin -v error -y -i $o/$i.mp4 -vf "fps=1:start_time=-0.5,scale=300:-1,tile=7x3:padding=6" -frames:v 1 -q:v 7 $o/$i.jpg; echo FIM $i
