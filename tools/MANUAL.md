# Manual de conteúdo (1/1/2027)

Reconstrução pedida pelo Tiago a 1/1/2027. Onde outro documento desta pasta disser diferente, vale este.

## Antes de desenhar: a história
1. Uma pessoa, um desejo, um obstáculo, um número. Cada batida liga-se à anterior por "mas" ou "logo". Se a ligação for "e depois", reescrever.
2. O gancho é uma frase concreta com conflito ou com algo que não bate certo. Não entrega a explicação. A resposta chega depois de 70% do vídeo, sempre que a história o permitir.
3. Nada de lista de três no meio. Nada de slogan no fim.
4. Um pedido: seguir, com o nome do próximo episódio. O próximo episódio tem de existir: registar em "Promessas" (separador Aprendizagens) e cumprir na semana seguinte.
5. Séries: Sem Suor "Aconteceu-me"; FWC "A conta escondida"; Contas Organizadas "Este dinheiro é seu?"; Rachar "É justo?"; O Nervo "Onde foi o dinheiro?"; WeddingOS "Se fosse hoje"; Invicta: ação, pessoas e regras do Porto.

## Imagem
6. Fotograma 0 completo: objeto, texto legível e valor final certo. Contadores nunca partem de zero no gancho.
7. Há sempre algo para ver: objeto 3D (`cena3d`), imagem real, ecrã real da app ou conversa. Texto sobre fundo liso não é um reel.
8. Não repetir a mesma gramática (título em cima, objeto, pergunta) em mais de metade dos reels da semana. Alternar com conversa (`reels/chat.html`) e imagem real.
9. Retirados: quadro branco, caras geradas por IA (usar iniciais), contadores no gancho.
10. Texto entre y 220 e 1570 e até x 962. Nada tapa números. A porta só mede as legendas: o texto pousado nos objetos vê-se à mão.

## Escrita
11. Bloqueado: "não é X, é Y", "Guarda para", travessões. Avisos: 👇, lista de três, "A regra:", "sozinho", "envia a quem". Dois avisos obrigam a reescrever.
12. Pergunta final só se alguém quiser mesmo responder. Escrever "Segue. O próximo: ..." ou "Segue. Próximo: ...", nunca "Segue: a seguir". Nunca o mesmo fecho em 4 semanas na mesma conta.

## Factos
13. Cada frase com número ou regra tem fonte na nota da linha. Dizer exatamente o que a fonte mede (pessoas não são casas).
14. Regras fiscais: dizer a que regime se aplicam. Conteúdo fiscal novo leva na nota "Validar no gabinete antes de aprovar".

## Selo de qualidade (obrigatório, desde 1/1/2027)

`python3 tools/selo.py lote.json` é a única porta. Junta a técnica, as contas, o arranque, o som, a escrita, o fecho, a zona segura e as regras do lote, e exige uma revisão independente.

1. Quem produz corre `selo.py` e corrige tudo o que não depende do revisor.
2. `selo.py lote.json --rever` cria uma folha por reel, com um fotograma por segundo. Um revisor que NÃO fez o vídeo (um subagente novo, lançado no fim da revisão semanal) vê as folhas e alguns fotogramas inteiros, compara cada frase com a fonte e escreve `revisao`: por, data, sha256, veredicto, notas.
3. A revisão fica presa ao ficheiro. Se o vídeo mudar, mesmo num pormenor, tem de ser revisto outra vez.
4. Resultado na coluna AK (selo) da folha: `SELO`, `CONDICIONADO: <o que falta ao Tiago>` ou `SEM SELO: <motivo>`. Quem produz nunca escreve `SELO` no próprio trabalho.
5. Só se propõe ao Tiago aprovar o que tem `SELO`, ou `CONDICIONADO` depois de ele confirmar.

O revisor bloqueia por: facto sem fonte ou errado, texto ilegível ou tapado, objeto sem sentido, história que é só uma lista, algo que um espectador note como artificial. Pergunta final: "parava o dedo nisto?". Se a resposta for não, é BLOQUEIA.

Regras do lote (4 ou mais reels): no máximo metade com a mesma composição e no máximo metade a acabar em pergunta.
O som é medido por código, mas só uma pessoa o ouve: até o Tiago ouvir o primeiro de cada música, a linha leva "ouvir o som".

## Medir
Dentro de cada conta e de cada formato: saídas antes dos 3 s, retenção, partilhas ÷ alcance, seguidores. Nenhuma conclusão antes de 5 episódios por série. Critério de paragem: se ao fim de 5 episódios a mediana das saídas antes dos 3 s não baixar pelo menos 10 pontos face aos reels anteriores da conta, o formato sai.
