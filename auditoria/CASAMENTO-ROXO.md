# Casamento Roxo, julgamento do Tyrion e morte do Tywin

24/12/2026. Conferido por script, **sem teste em jogo**. Arquivos: `clash_of_kings_purple_wedding_events.txt`, `13_ae_casamento_roxo.txt` (gatilhos e efeitos) e `00_ae_casamento_roxo.csv` (97 textos, só em inglês).

## Quando começa

Quando o Trono aceita Margaery (`clash_of_kings.21`, opção A), se o rei é Joffrey. No cenário de 8299 isso acontece nos primeiros dias; a festa vem de 200 a 260 dias depois. Uma vez por partida. Nada roda por pulso.

## A cadeia

| Evento | Quem | O que escolhe |
|---|---|---|
| 600 | Joffrey | Anões em justa, honrar os Tyrell (100 moedas) ou provadores |
| 601 | Olenna (IA) | Envenenar ou não. As escolhas do 600 mudam a chance |
| 602 | Mace, só se for de um jogador | Consentir ou proibir |
| 603 | Joffrey | Festa com veneno: beber, chamar Tyrion de copeiro ou largar a taça |
| 604 | Joffrey | Festa sem veneno: Tyrell contentes ou pão para o povo |
| 605 | Joffrey, se sobrevive | Acusar Tyrion, os Tyrell ou ninguém |
| 606 | Cersei, se ele morre | O mesmo |
| 607 | Tywin, ou o rei se Tywin faltar | Julgar, mandar para a Muralha ou soltar |
| 608 | Tyrion (IA) | Combate ou confessar |
| 609 | Senhor de Dorne | Deixar Oberyn lutar ou proibir |
| 610 | escondido | O combate |
| 611, 612 | Juiz | Culpado: morte, Muralha ou cela. Inocente: soltar ou quebrar a sentença |
| 613, 614 | Dorne e o Trono | Pedir a cabeça de Gregor, aceitar ou romper; entregar ou recusar |
| 615 | Senhor da Campina, se acusado | Pagar, entregar Olenna ou desafiar |
| 616 | Senhor da Campina | Manter a aliança com o novo rei ou levar Margaery para casa |
| 617 | Tyrion condenado (IA) | Matar Tywin e fugir, só fugir ou morrer |
| 618 | Tywin, só se for de um jogador | Chamar os guardas (50%) ou deixar Tyrion ir |
| 619, 620 | Trono | Pôr preço na cabeça de Tyrion; se ele é trazido, cela ou morte |

## Números

- **Veneno na taça:** mata em 88% das vezes, 35% com provadores.
- **Combate:** 30% Oberyn vence, 25% os dois morrem, 45% só Oberyn morre.
- **Tudo na IA, conta pelos pesos e com todos disponíveis:** Joffrey morre em 75% das festas, ou 60% das partidas de 8299, porque em 20% delas o noivado não sai (até a teste-26, 52% e 42%). Se Joffrey é de um jogador, Olenna usa os pesos antigos. Cersei e o Alto Pardal abrem depois, se os Tyrell mantêm o pacto.

## Limites

- A fuga precisa de Jaime ou Varys livres na corte do rei ou do Tywin. Sem eles, Tyrion é executado. Jaime costuma estar preso com Robb no começo de 8299.
- Se Tywin morre ou é preso no meio do julgamento, o rei julga. Se o Trono muda de casa, ou se Tyrion herda terra, o caso para e ele segue preso.
- Com o Casamento Vermelho na mesma partida: ele começa 20 dias depois da escolha de Robb, antes da festa. As duas cadeias não usam as mesmas marcas. Se Robb captura Tywin, o rei julga.
- Não há casamento de Tommen com Margaery: ele é criança. O 616 trata só da aliança.
- A fuga da Sansa com Mindinho não entra.
- Condenado à morte ou à cela, Tyrion perde o direito de herdar. Sem isso, ele herdaria o Oeste ao matar o pai.

## Roteiro de teste (T44)

Em um jogador. Salvar antes do passo 2.

1. Começar em 8299 com Joffrey (9316). Aceitar Margaery quando a carta chegar.
2. Console: `event clash_of_kings.600`. Escolher os anões. A festa chega em cerca de 30 dias; se vier sem veneno, carregar e repetir.
3. Escolher o tio como copeiro. Se Joffrey morre, o jogo segue com Tommen, e em 3 dias Tyrion é preso.
4. `play 190`: em 5 dias escolher o julgamento. Depois, `play 1` para a carta do Oberyn.
5. Repetir com Mace (1253) para ver o pedido da Olenna, e com Tywin até a condenação para ver o 618.
