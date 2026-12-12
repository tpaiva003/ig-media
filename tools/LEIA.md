# Reels automáticos da Invicta

- `render.py spec.json` gera `<out>.mp4` (1080x1920, 30 fps, H.264, AAC) a partir de fotos, com música original
  sintetizada por `music.py` (estilos: calm, build, drive). Correr a partir desta pasta (`cd tools`).
- Tipos de cena: `fill` (foto a ecrã inteiro com zoom lento), `card` (foto 16:9 sobre fundo desfocado),
  `ba` (antes em cima, depois em baixo, com cortina), `xfade` (várias fotos do mesmo sítio a fundir-se).
- Títulos sempre na zona segura (y entre 200 e 500), nunca travessões, nunca a palavra "GTA", sem marcas reais.
- Os caminhos nos exemplos apontam para o clone do repositório do jogo (`/home/claude/gta/media/...`): ajustar.
- Os vídeos vão para `invicta/` e são servidos por https://cdn.jsdelivr.net/gh/tpaiva003/ig-media@<commit>/invicta/<id>.mp4
  (fixar o commit no link).
