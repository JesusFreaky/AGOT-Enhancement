# Motim da Patrulha

24/12/2026. Conferido por script, **sem teste em jogo**. Arquivos: `for_the_watch_events.txt`, `15_ae_motim.txt` (gatilhos e efeitos) e `00_ae_motim.csv` (43 textos, só em inglês).

## Quando começa

Só em 8300, com Jon como Senhor Comandante. Se ele aceita Winterfell, não há motim.

- 10 dias depois da carta do Ramsay, ou
- 240 dias depois do início, se a carta não veio. Aí o assunto são os selvagens em Durolar.

## A cadeia

| Evento | Quem | O que escolhe | Perigo |
|---|---|---|---|
| 1 | Jon | Cavalgar para Winterfell (com a carta) | +3 |
| | | Navios para Durolar (sem a carta) | +2 |
| | | A Patrulha não toma parte | -2 |
| 2, 20 dias depois | Jon | Guardas na porta | -1, e mais chance na luta |
| | | Confiar nos irmãos | 0 |
| 3, 20 dias depois | Jon | Ceder aos oficiais | -4 |
| | | Prender um deles | -3 ou +2 |
| | | Manter a decisão | +1 |
| 4, 23 a 33 dias depois | escondido | O motim acontece ou não | |
| 5 | Jon | Lutar, chamar os leais ou chamar Fantasma | |
| 6 | Jon, se vive | Forca, cela ou perdão | |
| 10 | Jon, caído | Só leitura: ele está fora de ação | |
| 7 | escondido, 4 dias depois | O rito: Jon volta, ou morre de fato | |
| 11 | escondido | Rede de segurança, 30 dias depois da queda | |
| 8, 9 | escondido; novo comandante | Forca, abafar o caso ou assumir o crime | |

**Perigo:** começa em 3. As escolhas de `affc_jon_snow` contam: lealdade da Patrulha de 1 para cima tira 2; abaixo de -3 soma 2.

| Perigo | Chance de motim |
|---|---|
| 0 ou menos | 5% |
| 1 a 3 | 35% |
| 4 ou 5 | 65% |
| 6 ou mais | 85% |

**Chance de Jon viver na luta:** 35% sozinho, 70% com guardas, 75% chamando os leais (pede lealdade), 50% com Fantasma. As janelas dizem isso em palavras e avisam se Melisandre está perto ou não.

**Promessa de cavalgar:** se Jon sobrevive, ou se o motim não vem, 800 selvagens entram na guerra do Stannis pelo Norte, se ela ainda durar.

## A volta de Jon

Decisão do Arthur em 24/12/2026: se Melisandre está na Muralha, Jon **volta com certeza**. Vale igual para jogador e IA.

1. **A queda:** Jon não morre no jogo. Ele recebe o estado de viagem do AGOT (`travelling`), que pede regente e tira do comando, e a marca `do_not_disturb`. Continua comandante, então não há eleição.
2. **O rito, 4 dias depois:** se Melisandre está viva, livre e com Jon ou com Stannis no Forte da Noite, ele volta com o traço `resurrected_by_rhllor`. Se ela morreu ou saiu, ele morre de fato.
3. **O fim:** o estado de viagem sai nos dois casos. Outro evento, 30 dias depois da queda, limpa o que tiver sobrado. Os dois ficam agendados no save.

Se ela não estiver lá na hora da luta, a morte vale na hora, e a janela avisa isso antes.

**Limite:** nesses 4 dias, um assassinato já em andamento ainda poderia matar Jon. O jogo não tem como impedir isso por completo.

**Se um dia quiser a morte definitiva:** em `common/scripted_triggers/15_ae_motim.txt`, trocar o conteúdo de `jw_melisandre_trigger` por `always = no`. Nada mais muda.

## Se um jogador é o Jon

- **A partida continua.** Se ele morre de fato, pelos arquivos o AGOT passa o jogador para o comandante eleito (`on_action_events.txt`, `set_player_character`). Falta ver isso em jogo.

## O preço da volta (`for_the_watch.12`)

24/12/2026, sem teste em jogo. A volta continua garantida. 45 dias depois, uma janela mostra o que ficou para trás. Os irmãos da corte passam a temê-lo por 3 anos, e ele escolhe:

| Escolha | Custo |
|---|---|
| O menino morreu na neve | Perde "kind", ganha "ruthless", 5 anos vazio |
| Há uma Muralha para segurar | "Stressed", 3 anos vazio |
| Contar a verdade a Edd | "Depressed", menos prestígio, 1 ano vazio |
| Minha vigia terminou | Deixa a Patrulha pelo testamento do Robb. Só se o testamento chegou e o Norte ainda pode se erguer. 5 anos vazio |

"Hollow" (vazio): diplomacia -2, saúde -0,5, opinião geral -5, marcial +1.

O traço do AGOT para quem volta (`resurrected_by_rhllor`) traz `immortal = yes`. Não mexi nele.
