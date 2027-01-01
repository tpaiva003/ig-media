> **Ler primeiro `MANUAL.md`** (regras de história, imagem, escrita e portas, 1/1/2027). Onde for diferente do que está abaixo, vale o MANUAL.

# Motores de reels (todas as contas)

Estilos validados pelo Tiago (lista de aprovados em `aprovados.md`). Varia o estilo: nunca dois reels seguidos do mesmo estilo na mesma conta, e nenhum reel repete o assunto de um post da mesma conta.

| Estilo | Pasta | Como |
|---|---|---|
| Conversa de grupo (tipo chat) | `tools/reels` | `chat.html` com spec em `specs/` (ex.: RA-007, NV-reel-versoes, WO-reel-pedidos); ver `tools/reels/LEIA.md` |
| Tipografia rápida | `tools/reels` | `kinetic.html` (ex.: RA-008) |
| **Objetos em 3D** | `tools/cena3d` | `render.py <cena> saida.mp4`; ver `tools/cena3d/LEIA.md` |
| (retirado a 1/1/2027) Quadro branco desenhado à mão | `tools/quadro` | `wbkit.py`, exemplos `co.py`, `fw.py`, `ss.py`, `ra_ferias.py`; ver `tools/quadro/LEIA.md` |
| Vídeo real com texto (jogo, gravações de ecrã) | `tools/vreel` | `python3 vreel.py spec.json saida.mp4`; exemplos `in023.json` a `in025.json` |
| Montagem de fotos (antes e depois, dia e noite) | `tools` | `render.py spec.json` (secção abaixo) |

- Música original diferente em cada reel: `tools/reels/music2.py <duração> <saída.wav> <id> <calm|warm|upbeat|drive>`. Reels publicados à mão pelo Tiago (música em tendência na app) vão também numa versão `<id>-sem-musica.mp4` (`ffmpeg -an -c:v copy`).
- QA obrigatório antes de publicar: `python3 tools/qa_reels.py lista.json` (lista: id, mp4, brand, texts, caption, math). Só avança o que der OK. A porta final é `python3 tools/selo.py lote.json` (ver MANUAL, secção Selo de qualidade).
- Vídeos do jogo em bruto: `invicta/raw/AAAA-MM-DD/`, índice em `invicta/raw/INDEX.md`.
- Pastas de saída: semsuor, fwc, contasorg, rachar, onervo, weddingos, invicta. Link: https://cdn.jsdelivr.net/gh/tpaiva003/ig-media@<commit curto>/<pasta>/<id>.mp4

# Reels automáticos da Invicta

- `render.py spec.json` gera `<out>.mp4` (1080x1920, 30 fps, H.264, AAC) a partir de fotos, com música original
  sintetizada por `music.py` (estilos: calm, build, drive). Correr a partir desta pasta (`cd tools`).
- Tipos de cena: `fill` (foto a ecrã inteiro com zoom lento), `card` (foto 16:9 sobre fundo desfocado),
  `ba` (antes em cima, depois em baixo, com cortina), `xfade` (várias fotos do mesmo sítio a fundir-se).
- Títulos sempre na zona segura (y entre 200 e 500), nunca travessões, nunca a palavra "GTA", sem marcas reais.
- Os caminhos nos exemplos apontam para o clone do repositório do jogo (`/home/claude/gta/media/...`): ajustar.
- Os vídeos vão para `invicta/` e são servidos por https://cdn.jsdelivr.net/gh/tpaiva003/ig-media@<commit>/invicta/<id>.mp4
  (fixar o commit no link).
