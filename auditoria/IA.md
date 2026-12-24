# A IA administra melhor o reino (24/12/2026)

Pedido do Arthur: levar ao AGOT as melhorias de IA do Mythological e do Vanilla Enhancement, adaptadas. Nada disto foi testado em jogo.

## O que os saves mostraram

`python -B ferramentas/mede_ia.py save.ck2` (só leitura) mede ouro, obras e conselho.

| Save de observador | Obras novas | O que a IA fez |
|---|---|---|
| 8300 a 8310 | 401 | 282 guardas domésticas, 77 muralhas, 20 reforços de muralha em cidade, 4 mercados, nenhuma vila de castelo |
| 7900 a 7950 | 5.203 | 1.397 reforços de muralha em cidade, 1.397 muralhas de cidade e castelo, 497 guardas, 420 mercados, 116 vilas |

- Em 7950, 45% dos reis tinham 250 de ouro ou mais, e 29% tinham 600 ou mais.
- Em 8310, na teste-11, 16% dos governantes com conselho não tinham chanceler. (O número antigo, 411 de 731, estava errado: contava como vago o cargo ocupado por vassalo com terra.)
- Leitura: com pouco ouro, a IA compra o que cabe no bolso. Reforço de muralha custa 75 e mercado custa 150, então o mercado nunca chegava.

## O que mudou

| Assunto | Antes | Depois |
|---|---|---|
| Peso de vila e mercado | 95 a 101 | 150 a 162 |
| Peso de reforço de muralha | 91 a 95 | 32 a 40 |
| Primeiro quartel, estábulo, estaleiro e reforço | livres | a IA espera a obra de renda (`pesos_ia.py`). O jogador não tem trava |
| Guarda doméstica | 100 de ouro | 250 de ouro e a primeira obra de renda pronta |
| Ouro parado | sem uso | uma revisão por ano (`ae_ia.1` e `.2`) |
| Cargo vago ou conselheiro com menos de 8 | dependia do jogo | revisão anual (`ae_ia.3`) |
| Opção paga em evento | cara ou coroa | 324 eventos, mais 15 opções de resgate e chantagem, olham o ouro (`escolhas_ia.py`) |
| Herdeiro preterido (`dynasty.7` a `.9`) | sempre ia à guerra | pesa força, traços e amizade |
| Guerra de conquista devendo | sem peso | um quarto do peso, em 24 motivos de guerra |

### Revisão anual
- Uma checagem por governante da IA, de conde para cima, espalhada pelo ano.
- Começa com 190 de ouro (conde), 250 (duque) ou 350 (rei); até a teste-25 eram 225 para todos.
- Reserva que não é gasta: 40 para conde, 100 para duque, 200 para rei (eram 75, 150 e 300); mais 400 em guerra; mais 75 se for avarento ou paranoico.
- Paga 1,5 vez o preço do arquivo, como o jogador, e a obra leva o tempo normal. Quem está com empréstimo não constrói.
- Ordem: renda, depois muralha na fronteira com outro reino, depois quartéis. Quem é bom de guerra e fraco de contas às vezes arma antes.
- Se o prédio já existir quando a obra acabar, o ouro volta.
- Ficam de fora: selvagens (os prédios deles usam prestígio), nômades, ruínas, Outros, Patrulha e Guarda Real.

### Conselho
- Teste-26: o cargo é revisto com 10 de ouro e renda 0,7 (eram 25 e 2), e cargo vago aceita cortesão com 5 ou mais (eram 8).
- Cargo vago: cortesão com 8 ou mais. Troca: só cortesão com menos de 8, por outro com 13 ou mais. Vassalo, parente próximo e amigo ficam.
- Conde com renda menor que 2 não contrata, porque conselheiro recebe salário.

## O que ficou de fora
- Obras de raças, guarda real e soldados comprados na guerra: não são do AGOT ou dariam tropa do nada.
- Bônus de dificuldade: escolha do Arthur.
- Casamento, aliança, tutor e tática de exército: decididos dentro do programa. As leis e os motivos de guerra do AGOT já olham força e traços.
- Valíria e os pesos das cadeias da história.

## Riscos para olhar no jogo
- Obra de renda no AGOT se paga devagar: um mercado de 150 de ouro rende 2,5 por ano antes dos bônus. O ganho aparece em décadas.
- Se a IA deixar as cidades fracas demais em cercos, voltar o peso de `ct_wall_q`.
- Se o jogo tirar do cargo quem o evento pôs, haverá troca repetida todo ano.
- Comparar um save de 10 anos novo com `mede_ia.py`: guardas perto de 282 ou mercados perto de 4 quer dizer que não funcionou.
