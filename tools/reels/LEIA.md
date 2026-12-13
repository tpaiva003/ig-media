# Reels por spec (estilos aprovados pelo Tiago em dez 2026)

    cd tools/reels && python3 render.py specs/RA-007.json saida.mp4
    python3 render.py specs/RA-007.json saida.mp4 --frames 1,9.5,20   # só imagens de controlo

Dois estilos, validados no Rachar:
- `chat` (RA-007): conversa de telemóvel. Cenas em grupo ou a dois, horas, "a escrever…", separadores de dia,
  link com pré-visualização na cor da marca, sobreposições de texto e cartão final da marca.
- `kinetic` (RA-008): tipografia rápida, batidas `pop`, `shake`, `list` e `count`, fundo de destaque.

Cada marca entra pelo `theme` do spec (cores e letras em `fonts/`). Exemplos: RA-007, RA-008 (Rachar),
WO-reel-confirmacoes (WeddingOS), NV-reel-versoes (O Nervo).

Regras: texto natural, sem travessões, só factos verdadeiros sobre os produtos, "Exemplo ilustrativo." no ecrã.
Caras em `faces/`: geradas por IA, pessoas que não existem, CC0 (github.com/faker-js/assets-person-portrait).
Letras: Space Grotesk, Inter, Fraunces e Roboto (OFL ou Apache 2.0). Música original sintetizada em `music.py`.
