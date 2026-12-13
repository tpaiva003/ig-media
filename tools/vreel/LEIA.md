# vreel: reel vertical a partir de vídeos

`python3 vreel.py spec.json saida.mp4`

Spec: `{"id", "mood", "segments": [{"src", "start", "dur", "kicker"?, "title": [linhas], "size"?, "label"?, "x_off"?}], "end": {"title": [...], "dur"}}`

- Vídeo horizontal: fica ao centro (altura 1000, corte centrado, `x_off` desloca o corte) sobre o mesmo vídeo desfocado. Vídeo vertical: ecrã inteiro.
- Texto no estilo da Invicta (rótulo laranja, título branco, rodapé @invicta.porto.game). No máximo 2 linhas de título com size 62 a 70, para não tapar o vídeo.
- `end`: cartão final com pergunta à comunidade sobre o último trecho desfocado.
- Música com `../reels/music2.py` (id e mood da spec). Para outras marcas, adaptar cores, letra e rodapé em `overlay()`.
