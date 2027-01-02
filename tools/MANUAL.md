# Manual de conteúdo (1/1/2027)

Reconstrução pedida pelo Tiago a 1/1/2027. Onde outro documento desta pasta disser diferente, vale este.

## Fluxo oficial (2/1/2027, aprovado pelo Tiago; vale sobre tudo o resto)
«Parece-me mais sólido que o atual. Manter a consistência na imagem, no texto e no som, e acrescentar variabilidade.»

**O que é sempre igual** está em `tools/formatos.json`, campo `fixo` e `contas`: resolução, letra e cor de cada marca, tamanho e tempo do texto, zona segura, som só de gravações reais com volume entre -19 e -13 LUFS. O `selo.py` mede a resolução, o volume e a origem do som e da imagem; `variedade.py leitura` mede o tempo de leitura. A letra e a cor vêm do gerador e são vistas pelo revisor.

**O que tem de mudar**: modelo, abertura, imagem, fecho e som. O `variedade.py` mede.
- Nunca o mesmo modelo duas vezes seguidas na mesma conta; no máximo 2 destas 5 coisas iguais ao reel anterior da conta.
- No máximo 2 reels do mesmo modelo por semana, somando todas as contas.
- O mesmo clip não volta antes de 28 dias, em conta nenhuma.
- No máximo 2 formatos «a testar» por semana.

**Passos, por esta ordem**
1. `python3 tools/variedade.py sugerir RA CO WO FW NV SS IN`: modelos possíveis, abertura e fecho de cada conta.
2. História e três aberturas em texto (secção seguinte). Dado com fonte aberta, ou sem dado.
3. Guião em `tools/guioes/` com `tools/real/montar.py`, receita de som em `tools/som_real/receitas/`.
4. Lote com modelo, abertura, imagem, fecho, som e clips: `python3 tools/variedade.py verificar lote.json`. Só se monta o que der `VARIEDADE OK`.
5. Montar com `tools/real/tudo.sh`. Espectadores de teste, revisor e `selo.py`.
6. Folha em `rascunho`. Só o Tiago aprova. Depois de aprovado: `variedade.py registar lote.json`.

**Formatos novos.** O catálogo tem três estados: `em uso`, `a testar` e `por fazer` (falta alguma coisa, dita em `precisa`). Em cada revisão semanal propõe-se ao Tiago no máximo um formato novo, com um piloto já testado. Um formato passa a `em uso` quando o piloto passa nos testes e o Tiago o aprova; sai ao fim de 5 publicados se não segurar mais gente do que a mediana da conta.
- `sondagem`: o dado é a resposta a uma pergunta feita a quem vê. Foi a maneira de a estatística deixar de interromper a história.
- `dois-lados`: ecrã dividido, o que se imagina em cima e a verdade em baixo.
- Exceções às secções seguintes: as durações são as de `formatos.json`; a `sondagem` pode mostrar as percentagens das respostas; o dado é obrigatório só quando há fonte boa; o catálogo manda sobre a lista antiga de sete modelos.
- O que os dois pilotos ensinaram (2/1/2027): metade do ecrã às escuras parece avaria; «comeste 9 €» soa mal, diz-se «o teu prato custou 9 €»; fundo desfocado e parado durante 6 s faz sair; sem pessoas nem talão, não parece verdade.
- Os formatos `curto` não precisam das seis batidas: só gancho, resposta (20% a 75%) e fecho.

## Modelos e variações (2/1/2027, vale sobre o resto)
Pedido do Tiago: «várias variações e modelos; o foco é agradar e captar a pessoa que estiver a ver».

**O que os 17 reels medidos dizem (até 27/12/2026)**
- As pessoas ficam cerca de 6 s, dure o vídeo 12 ou 29 s. Por isso o que interessa acontece nos primeiros 6 s e o reel tem 9 a 16 s. Mais de 20 s só com razão escrita no guião.
- O melhor de todos (IN-003: 30 746 pessoas, 1 375 partilhas) tem 14,6 s, um sítio que as pessoas reconhecem como seu, movimento desde o primeiro fotograma, nenhuma lição e música escolhida à mão no Instagram. É um só caso e mistura tudo isto: serve de pista, não de prova.
- Nas seis contas de marca a mediana é de 8,5 pessoas por reel. Com isto, nenhum modelo se prova nem se reprova pelos números. Não escrever «funciona» sem alcance.

**Sete modelos.** Campo `modelo` no guião. Nunca o mesmo modelo duas vezes seguidas na mesma conta, e no máximo dois reels com o mesmo modelo por semana em todas as contas.
| Modelo | O que se vê | Serve melhor | Exemplo |
|---|---|---|---|
| `conta-que-falta` | o objeto, e um painel que soma linha a linha | O Nervo, Contas Organizadas | NV-008f |
| `e-justo` | uma cena em que alguém fica a perder e se cala; acaba em pergunta | Rachar | RA-012g |
| `momento` | o pior segundo possível, com corte de som; depois o porquê | WeddingOS | WO-011g |
| `conversa` | mensagens verdadeiras no telemóvel; a última responde à primeira | FWC, Rachar | FW-022g |
| `detetive` | uma afirmação estranha, alguém vai ver, surpresa | Sem Suor | SS-030g |
| `pergunta-ao-dinheiro` | pergunta direta a quem vê, sem personagem | Contas Organizadas, FWC | CO-022g |
| `lugar` | um sítio do Porto ou do Norte em movimento, uma frase, sem lição | Invicta | IN-003 |

**Três aberturas por reel, antes de haver imagem (obrigatório)**
1. Escrever três versões em texto, com a primeira frase diferente a sério: uma cena, uma fala, uma pergunta. Um ficheiro, nomes neutros.
2. Dois espectadores simulados (um com pressa no sofá, outro de 50 e tal anos sem som) dizem qual os fazia parar, o que soa falso, a quem enviavam, e nota de 0 a 10.
3. Abaixo de 6 nos dois, a ideia cai. Um 7 e um 3 pode ser público certo: fica se quem deu 7 for o público da conta.
4. Lidos os cinco seguidos, não podem ser a mesma história (nome próprio, azar com um número, moral). Máximo metade do lote com personagem com nome.
5. As aberturas que perderam ficam guardadas no guião (`aberturas`). Só se reutilizam noutro dia e com outra imagem.

**O que os espectadores ensinaram a 2/1/2027**
- A imagem tem de ser o que a frase diz. «Sopa» com um prato de massa destrói a confiança. Sem imagem certa, muda-se a história.
- Nada de coincidência perfeita («um ano depois, exatamente»). Quem pede emprestado devolve, e diz-se.
- O que custa dinheiro diz-se: horas extra de DJ pagam-se.
- «Café» é bica antes de ser negócio. Dizer «negócio» na primeira frase.
- Fim com fala ou pergunta verdadeira prende; fim com conselho de folheto faz sair.
- Cada frase lê-se de uma vez: duração mínima do plano = 0,2 s por palavra + 0,4 s, e nunca menos de 1,6 s. (Substitui os «3 s por frase».)

**Música:** o Make não consegue pôr música do Instagram. Nos reels que o Tiago quiser empurrar, publicar à mão com uma música escolhida na app. É a única diferença do IN-003 que ainda não testámos nas outras contas.

### Dado provado (pedido do Tiago, 2/1/2027)
- Cada reel leva um dado verdadeiro que mostra que aquilo acontece a mais gente. A fonte abre-se antes de escrever: quem, quantos, país, ano e a pergunta exata. Sem fonte boa, vai sem dado.
- No ecrã, uma só percentagem e a linha da fonte. Tabelas de três linhas não se leem em 3 s. O resto, incluindo o que contraria a história, vai na legenda.
- Portugal primeiro (Eurostat, INE). Dado estrangeiro diz o país. Um dado dos Estados Unidos sobre impostos atrapalhou o vídeo do IVA: melhor nenhum do que um fraco.
- O dado entra depois do pior momento, nunca a meio de uma pergunta e da resposta. O dado prova o que mede: «dividiam por igual» não é «calavam-se».
- Ponte: entre o problema e o pagamento mostra-se a decisão (a Rita quis dizer que não e calou-se). O que é «e se» passa-se num sítio ou numa mesa visivelmente diferente.
- A pessoa da história aparece até aos 3 s. Modelos de banco só em papel neutro (`papel_neutro`), nunca como enganados ou endividados.

### Teto do banco de imagens (medido a 2/1/2027)
Quatro rondas, oito espectadores simulados, quatro reels: compreensão 7 a 10, mas realismo entre 5 e 8 e quase sempre abaixo da média de 7. As críticas repetem-se: pessoas e salas que não colam, clips de anúncio, nunca se vê a app. Mais rondas de montagem não resolvem. Não repetir testes até sair uma nota boa: muda-se a imagem. Próximo passo: filmar no telemóvel (`guioes/RA-012.planos-telemovel.md`) e usar o ecrã verdadeiro da app.

## Antes de desenhar: a história
1. Uma pessoa, um desejo, um obstáculo, um número. Cada batida liga-se à anterior por "mas" ou "logo". Se a ligação for "e depois", reescrever.
   A pessoa tem nome e aparece na imagem. O que lhe correu mal diz-se na primeira frase ("A Marta gastou 230 € que não eram dela"). Um objeto com frases soltas não é uma história.
   Frases inteiras, que um amigo diria em voz alta. Uma ideia e no máximo dois números por frase. Nenhuma palavra técnica sem se perceber pelo contexto ("sinal", "regime", "cruzar fontes" ficaram de fora).
   Cada frase fica o tempo de a ler (regra em «Modelos e variações») e a imagem muda com ela: se tirar o texto, a imagem ainda conta o essencial.
   A história é exemplo ou é real. Se for exemplo, a legenda diz "História ilustrativa". Nunca prometer no vídeo o que a app não faz: confirmar no produto.
   **Estrutura fixa (o Tiago mostrou um reel a uma pessoa e ela não percebeu, 1/1/2027):**
   a) *Desejo*: o que a pessoa quer, visível na imagem ("O Vasco ia comprar este café").
   b) *Problema*: alguém ou algo mete-se no caminho, dito em fala ("Não compres!").
   c) *Pior momento*: o que está quase a perder ("quase desistiu do sonho"). Sem isto ninguém se importa.
   d) *Viragem*: a pessoa faz uma coisa concreta e vê-se a fazê-la (vai à rua procurar o rival).
   e) *Desfecho visível*: um objeto muda (À VENDA passa a VENDIDO). Nunca um sorriso sem razão.
   f) *Lição numa frase*, tirada do que se acabou de ver.
   Regras: ordem cronológica (se o gancho mostra o fim, a frase seguinte diz "Começou assim"). Um só problema por vídeo e nada para contar ou calcular se a história viver sem isso. Quem fala, fala em balão preso à cabeça. O que é imaginado começa por "E se" e vai em sépia com moldura (`ese` na cena), e depois volta-se à realidade. Termos como IVA explicam-se em quatro palavras. O "próximo" também tem de ser percebido por quem nunca viu a conta.
   Teste final antes de desenhar: contar a história em voz alta em 15 segundos. Se for preciso explicar, reescrever.
   O erro da personagem tem de ser um erro que gente inteligente comete mesmo. Perguntar: «alguém que conheço já fez isto?». Se for preciso a pessoa ser distraída ou ignorante, trocar o erro (o Tiago, 1/1/2027: «25% confundido com 25 €» não era credível). Ler a lição fora do contexto: se puder querer dizer outra coisa, reescrever.
2. O gancho é uma frase concreta com conflito ou com algo que não bate certo. Não entrega a explicação. A resposta chega depois de 70% do vídeo, sempre que a história o permitir.
3. Nada de lista de três no meio. Nada de slogan no fim.
4. Um pedido: seguir, com o nome do próximo episódio. O próximo episódio tem de existir: registar em "Promessas" (separador Aprendizagens) e cumprir na semana seguinte.
5. Séries: Sem Suor "Aconteceu-me"; FWC "A conta escondida"; Contas Organizadas "Este dinheiro é seu?"; Rachar "É justo?"; O Nervo "Onde foi o dinheiro?"; WeddingOS "Se fosse hoje"; Invicta: ação, pessoas e regras do Porto.

## Estruturas e princípios (obrigatório no lote, campo `guiao`)
Escolhe-se UMA estrutura por reel e marcam-se as seis batidas em segundos. O selo confirma a ordem e o sítio: gancho ou desejo no fotograma 0 (com gancho, o desejo chega até aos 3 s), problema até aos 5,5 s, viragem entre 30% e 75%, desfecho entre 60% e 92%.
- `MAS/LOGO` (ABT, Randy Olson): situação, MAS problema, LOGO ação. Por defeito, para histórias curtas.
- `ESPINHA` (Story Spine, Kenn Adams): todos os dias..., até que um dia..., por causa disso..., até que finalmente... Para hábitos que mudam.
- `CIRCULO` (Story Circle, Dan Harmon): sai do conforto e volta mudado; o último plano repete o primeiro com uma diferença. Para erros próprios (Sem Suor).
Depois passa-se a história por quatro perguntas:
1. *Curiosidade* (Loewenstein): que pergunta fica aberta aos 3 s, e só fecha no desfecho?
2. *Colar na memória* (SUCCESs, Heath): há um objeto concreto que a pessoa consegue descrever amanhã?
3. *Partilha* (STEPPS, Berger): a quem é que alguém envia isto, e o que diz dele próprio ao enviar? Escrever em `partilha`. O Instagram dá peso ao tempo de visualização e aos envios por alcance.
4. *Carga* (Mayer): uma ideia de cada vez, texto curto ao lado do que mostra, nada no ecrã que não sirva a frase.
Guião antes da imagem: `tools/guioes/<ID>.json`, com frase, plano e som de cada momento (exemplo: FW-022f).

## Realismo
- Pelo menos metade dos reels da semana usa imagem real: filmagem (`filmagem`) ou ecrã verdadeiro da app (`app`). Bonecos 3D (`3d`) são a exceção, para o que não se consegue filmar.
- Filmagem só de banco com licença comercial confirmada na página do próprio clip, ou gravada pelo Tiago. Nunca gerada por IA: alguns bancos misturam as duas, por isso confirma-se clip a clip.
- Mãos, objetos e lugares, sem caras reconhecíveis. Não se põe uma pessoa real a fazer de endividada, enganada ou desleixada.
- Coerência: a mesma luz, a mesma cor e os mesmos objetos do princípio ao fim. Nada com dólares, matrículas ou letreiros estrangeiros visíveis. Um objeto repete-se (o frasco da Ana).
- Mixkit: a maioria dos clips é «Restricted» (só uso pessoal). Na página do clip, `copyrightNotice` tem de ser `Free`. Os outros não se usam.
- Montagem: `tools/real/montar.py guiao.json pasta_clips saida.mp4`, depois `som_real/misturar.py`. Exemplo completo: `guioes/NV-008f.json`. O objeto da história (a mesa, com a etiqueta do preço) abre o vídeo e volta mudado no desfecho.
- Limite dos bancos: percebe-se que são clips juntos e não é a mesma pessoa. Filmado pelo Tiago no telemóvel vale mais do que qualquer banco. Lista de planos em `guioes/`.
- Cada vídeo leva `<video>.imagem.json`: tipo, sha256 e, nas filmagens, cada plano com id, fonte, licença, `ia: false`, `cara: false`.
- Cada custo ou passo tem a sua própria imagem. Nada de letra a fingir de manuscrita nem papéis colados: números e somas vão num painel limpo (`conta` no guião) que cresce linha a linha.
- Ritmo: plano novo a cada 1,5 a 3,5 s; grande plano no pior momento; o plano mais calmo vem logo antes da viragem.
- Voz: só humana e gravada. Sem voz gravada, vai sem voz. Nunca voz sintética.

## Imagem
6. Fotograma 0 completo: objeto, texto legível e valor final certo. Contadores nunca partem de zero no gancho.
   Etiqueta da marca sempre visível, com o que a conta é ("O Nervo · orçamentos para PME").
   Elenco: `cena3d/mundo.js` tem bonecos com humor, braços e olhar, mais cartões, lojas, carro, frasco e relógio. A cara mostra o que a pessoa sente em cada frase.
   Cartões: nunca por cima de caras, nunca cortados na margem, letra que se leia no telemóvel. Cada marca com a sua cor de cenário.
7. Há sempre algo para ver: objeto 3D (`cena3d`), imagem real, ecrã real da app ou conversa. Texto sobre fundo liso não é um reel.
8. Não repetir a mesma gramática (título em cima, objeto, pergunta) em mais de metade dos reels da semana. Alternar com conversa (`reels/chat.html`). Metade do lote tem imagem real (secção Realismo).
9. Retirados: quadro branco, caras geradas por IA (usar iniciais), contadores no gancho.
10. Texto entre y 220 e 1570 e até x 962. Nada tapa números. A porta só mede as legendas: o texto pousado nos objetos vê-se à mão.

## Escrita
11. Bloqueado: "não é X, é Y", "Guarda para", travessões. Avisos: 👇, lista de três, "A regra:", "sozinho", "envia a quem". Dois avisos obrigam a reescrever.
12. Pergunta final só se alguém quiser mesmo responder. Escrever "Segue. O próximo: ..." ou "Segue. Próximo: ...", nunca "Segue: a seguir". Nunca o mesmo fecho em 4 semanas na mesma conta.

## Som (critério do selo, pedido do Tiago a 1/1/2027)
Só gravações reais, feitas com microfone por pessoas. Nada sintetizado por código, nada gerado por IA, nenhuma música de fundo feita por máquina.
- Cada reel tem uma receita em `som_real/receitas/<id>.json` e mistura-se com `som_real/misturar.py`. A biblioteca está em `som_real/catalogo.json`: cada som com autor, página e licença CC0. Som novo só entra com esses três dados confirmados na fonte. Fontes boas: Freesound (CC0), FSD50K. Bibliotecas que dizem "generated", "synth" ou "AI" ficam de fora.
- Primeiro o sítio (restaurante, rua, oficina, praia), depois os objetos que se veem mexer, cada um no momento certo. O som conta a história: quando corre mal, o ambiente afasta-se e fica um objeto.
- Música só quando existe dentro da cena (o DJ do casamento) e cortada com a ação.
- Não repetir a mesma amostra igual: variar `vel` e `de`. Não limpar o chiado acima de 12 dB, porque fica a soar a água.
- Rever com `som_real/ver.py`: os objetos têm de sobressair do ambiente. O código prova a origem, mas não ouve: a linha leva sempre "ouvir o som real" até o Tiago confirmar.
- O `selo.py` bloqueia qualquer reel sem `<video>.som.json`.

## Factos
13. Cada frase com número ou regra tem fonte na nota da linha. Dizer exatamente o que a fonte mede (pessoas não são casas).
14. Regras fiscais: dizer a que regime se aplicam. Conteúdo fiscal novo leva na nota "Validar no gabinete antes de aprovar".

## Selo de qualidade (obrigatório, desde 1/1/2027)

`python3 tools/selo.py lote.json` é a única porta. Junta a técnica, as contas, o arranque, o som, a escrita, o fecho, a zona segura e as regras do lote, e exige uma revisão independente.

0. **Espectador frio, antes de renderizar.** `python3 tools/cena3d/frio.py <pasta> <cena> ...` cria folhas com nomes neutros (para outros vídeos, `selo.py --rever` e mudar os nomes). Um subagente novo vê só as folhas, sem legenda, notas, marca ou objetivo, e responde: o que percebeu nos primeiros 2 s; a história em duas frases; quem é, o que queria, o que correu mal; em que segundo se perdeu; o que lhe pedem no fim; o que está feio ou tapado; notas de 0 a 10 de compreensão, vontade e beleza.
   São dois espectadores novos por volta: um de 35 anos a fazer scroll e outro de 55, pouco à vontade com contas e tecnologia (num modelo mais simples). Cada um diz também qual é a mensagem numa frase e se o erro da personagem é credível («conheces alguém que já fez isto?»). Um «não» de qualquer um obriga a mudar o erro.
   Cada um dá também notas de 0 a 10 a `vontade` ("via até ao fim e enviava a alguém?"), `beleza` e `realismo` ("parece feito por pessoas ou por uma máquina?"). Nenhuma abaixo de 6 e média de 7 ou mais em cada. Ser percebido deixou de chegar.
   Passa se os dois contarem a mesma história, acertarem na mensagem, nenhum der menos de 6 e a média for 7 ou mais. Uma pessoa real vale mais do que os dois: se alguém a sério não perceber, o reel volta atrás, diga o teste o que disser. Se não passar, reescreve-se a história (não só a frase) e testa-se com OUTRO subagente. Repete-se até passar, no máximo 4 voltas; depois disso a ideia cai.
   Mesmo quando passa, faz-se uma ronda de melhoria com as críticas de imagem. Depois de renderizar, o teste final é sobre o mp4 e fica em `compreensao` no lote, preso ao sha256.
1. Quem produz corre `selo.py` e corrige tudo o que não depende do revisor.
2. `selo.py lote.json --rever` cria uma folha por reel, com um fotograma por segundo. Um revisor que NÃO fez o vídeo (um subagente novo, lançado no fim da revisão semanal) vê as folhas e alguns fotogramas inteiros, compara cada frase com a fonte e escreve `revisao`: por, data, sha256, veredicto, notas.
3. A revisão fica presa ao ficheiro. Se o vídeo mudar, mesmo num pormenor, tem de ser revisto outra vez.
4. Resultado na coluna AK (selo) da folha: `SELO`, `CONDICIONADO: <o que falta ao Tiago>` ou `SEM SELO: <motivo>`. Quem produz nunca escreve `SELO` no próprio trabalho.
5. Só se propõe ao Tiago aprovar o que tem `SELO`, ou `CONDICIONADO` depois de ele confirmar.

O revisor bloqueia por: facto sem fonte ou errado, texto ilegível ou tapado, objeto sem sentido, história que é só uma lista, algo que um espectador note como artificial. Pergunta final: "parava o dedo nisto?". Se a resposta for não, é BLOQUEIA.

Regras do lote (4 ou mais reels): no máximo metade com a mesma composição e no máximo metade a acabar em pergunta.
Trocar só o som não obriga a repetir o espectador frio nem a revisão: ficam presos à imagem (`imagem`).

## Medir
Dentro de cada conta e de cada formato: saídas antes dos 3 s, retenção, partilhas ÷ alcance, seguidores. Nenhuma conclusão antes de 5 episódios por série. Critério de paragem: se ao fim de 5 episódios a mediana das saídas antes dos 3 s não baixar pelo menos 10 pontos face aos reels anteriores da conta, o formato sai.

## Ecrãs verdadeiros das apps
- Quando o reel fala de um produto, mostra-se a app a funcionar, gravada por nós: corre-se a app localmente com uma conta demo e dados inventados, nunca dados reais nem a base de dados de produção. No guião, o plano leva `app: {clip, in}` e o vídeo fica dentro do telemóvel, com um clip desfocado por trás.
- Só se mostra o que a app faz mesmo. Se a história precisa de uma função que não existe, muda-se a história.
- Contas Organizadas: os reels são sobre os temas de quem tem um negócio (IVA, prazos, faturas, recibos). O portal entra de vez em quando, no máximo 1 em cada 4 (pedido do Tiago, 2 jan 2027: «não precisa de ser do Portal», «algumas vezes, mas não sempre»).

## O que aprendemos com RA-012 e CO-022 (versões k, l e m, 2 jan 2027)
- A app verdadeira funciona melhor com UM ecrã que mostra a conta inteira (quem paga quanto). Formulários a serem preenchidos fazem as pessoas sair.
- Uma história, um momento. «Na vez seguinte» com pessoas novas perde toda a gente.
- A estatística a meio da história foi o ponto de saída em todos os testes do Rachar. Pôr o dado na legenda ou no 1.º comentário, ou ter um dado português que caiba na frase. Decisão do Tiago.
- Duas pessoas parecidas não passam por uma: se o banco não tem mais filmagem da mesma pessoa, a segunda parte vai sem cara.
- O realismo fica entre 4 e 5 com modelos de banco, em seis espectadores. Não fazer mais rondas de montagem: filmar pessoas ou mãos verdadeiras.
