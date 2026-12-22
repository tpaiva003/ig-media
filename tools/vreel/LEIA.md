# vreel: reel vertical a partir de vídeos

`python3 vreel.py spec.json saida.mp4`

Spec: `{"id", "mood", "segments": [{"src", "start", "dur", "kicker"?, "title": [linhas], "size"?, "label"?, "x_off"?}], "end": {"title": [...], "dur"}}`

- Vídeo horizontal: fica ao centro (altura 1000, corte centrado, `x_off` desloca o corte; `fgh` (ex.: 680) mostra o plano mais largo, para ver a envolvência) sobre o mesmo vídeo desfocado. Vídeo vertical: ecrã inteiro.
- Texto no estilo da Invicta (rótulo laranja, título branco, rodapé @invicta.porto.game). No máximo 2 linhas de título com size 62 a 70, para não tapar o vídeo.
- `end`: cartão final com pergunta à comunidade sobre o último trecho desfocado.
- Música com `../reels/music2.py` (id e mood da spec). Para outras marcas, adaptar cores, letra e rodapé em `overlay()`.

## Capa dos reels (desde 22/12/2026)
- O publicador do Make usa a coluna AJ (`capa_ms`) da folha como frame de capa (milissegundos). Vazio = primeiro frame (0).
- A capa é o frame de abertura: no primeiro 1,4 s o reel mostra o título grande ao centro (etiqueta laranja + 2 a 4 palavras, texto dentro do corte 3:4 da grelha, entre y 700 e 1150), por cima do plano mais reconhecível. Depois entra o texto normal. Ver `in033.json` e `invicta/capas/IN-033-texto.png`; o título sobrepõe-se com ffmpeg `overlay=...:enable='lt(t,1.4)'` e `-maxrate 4M` para ficar abaixo de 5 Mbps.
- Regra: a capa é o título do episódio, nunca o fim da história (num quiz, a pergunta e nunca a resposta). Pôr `700` em AJ.
- Reels manuais: mandar ao Tiago o JPEG da capa (`invicta/capas/<id>.jpg`) para "Editar capa > Adicionar da galeria".
