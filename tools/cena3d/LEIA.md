# cena3d: reels com objetos em 3D (desde 1/1/2027)

`python3 render.py <cena> saida.mp4 --mood calm|warm|upbeat|drive` (instala o Three.js na primeira vez; cerca de 3 a 4 minutos por reel, sem placa gráfica)
`python3 render.py <cena> pasta --frames 0,1,4,9` tira imagens de controlo. `--zonas` verifica se o texto está na zona segura.

Cada cena é um ficheiro em `cenas/`: constrói o cenário, devolve `dur`, `css` (letras e cores), `nota`, `som`, `textos` e `update(t)`. Copiar a mais parecida e mudar objetos, câmara e guião. Nunca `Math.random` nem `Date.now`: usar `rng(semente)`.

| Conta | Mundo visual | Exemplo |
|---|---|---|
| Rachar | mesa depois do jantar, talão, marcador, copos | ra012 |
| Contas Organizadas | secretária clara, calendários, cartões, carimbo | co022 |
| Sem Suor | bancada noturna, papéis, luz laranja | ss030 |
| WeddingOS | mármore, vela, papel, alianças | wo011 |
| O Nervo | armazém escuro, caixa de produto, blocos à escala | nv008 |
| FWC | casas portuguesas ao anoitecer, frasco, moedas | fw018 |

Nada de notas de banco, logótipos, marcas ou documentos oficiais. Quantidades desenhadas à escala dos números.
