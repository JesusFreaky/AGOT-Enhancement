# O Jovem Griff

Cadeia de 18 eventos (`events/young_griff_events.txt`), 4 deles escondidos. Vale para 8299 e 8300. Só inglês. **Nada foi testado em jogo.**

## O que muda no que o AGOT já tinha

| Antes | Agora |
|---|---|
| 8299: a invasão era sorteada, com base de 40 anos | Perto de 300 dias depois do início, a Companhia decide se parte. Se vai, desembarca uns 45 dias depois, no começo de 8300 |
| 8299: lugar do desembarque sorteado | Pela cadeia, no Poleiro do Grifo. O sorteio antigo continua para os outros caminhos |
| 8300: Dorne decidia sobre Aegon em 50 a 80 dias, antes da conversa de Doran com Arianne | Dorne recebe a carta em 135 dias. Se Arianne for, a decisão do AGOT vem 30 dias depois |

A guerra, os exércitos e o casamento com Daenerys continuam os do AGOT (`invasions.1`, `invasions.2`, `invasions.100`). A invasão não acontece duas vezes: a marca `aegon_invasion` do AGOT continua valendo, e a cadeia confere de 45 em 45 dias, até 8304, se ele já desembarcou.

## Os acontecimentos

| Evento | Quem decide | O que acontece |
|---|---|---|
| `.1` | escondido | Confere se a Companhia está livre |
| `.2` | Capitão da Companhia | Oeste agora, esperar Daenerys (uma vez) ou recusar. Connington já volta do Roine com escamagris |
| `.3` | Trono | Sinal 35 dias antes: ignorar, pagar 400 (35% de atrasar meio ano) ou pôr vigias |
| `.4`, `.5` | escondidos | Desembarque e marcação do resto |
| `.6` | Connington | Esconder e apressar, contar a Aegon ou cortar o dedo (40% de cura) |
| `.7` | Aegon | O homem de luvas quer marchar já: seguir, esperar aliados ou mandar tirar as luvas |
| `.8`, `.18` | escondido e Aegon | Um ano e meio a dois anos depois, Connington morre. Ficar ao lado dele tem 10% de contágio |
| `.9` | Aegon | Carta sem nome sobre o sangue dele. **O jogo nunca confirma nem nega** |
| `.10` | Trono | Mandar a Campina, espalhar que ele é falso ou deixar que briguem |
| `.11` | Mace | Marchar, adiar ou escrever a Aegon em segredo |
| `.12` | Doran | Mandar Arianne, pedir provas, juntar-se já ou entregar a carta ao Trono |
| `.13` | Trono, só 8300 | Kevan conserta o reino e sente que algo está errado: guardas, deixar ou mandar embora |
| `.14` | Aegon, só 8300 | Varys insinua o crime. Consentir ou proibir; ele pode desobedecer |
| `.15` | Trono, só 8300 | Kevan morto ou salvo por pouco: culpar os Tyrell, abrir as paredes ou calar |
| `.16`, `.17` | escondido e Mace | Quando Aegon luta pelo Trono, a Campina escolhe: rei, demora ou dragão |

Kevan, Varys e Connington só morrem por estes eventos se forem da IA. Kevan não morre se for para o Rochedo.

## Ligações com as outras cadeias

- **Dorne:** se Doran contou tudo a Arianne, ela tende mais a Aegon. Se o Trono espalhou que ele é falso, menos. Quem já escolheu Aegon não recebe a decisão final de `dornish_plan.9`.
- **Cersei:** Margaery presa ou morta triplica a chance de a Campina ir para Aegon.
- **Casamento Roxo:** se Dorne já rompeu com o Trono, a carta não chega.

## Simulação (40 mil partidas, só IA)

| | 8299 | 8300 |
|---|---|---|
| Aegon desembarca | 91,3% | já está em terra |
| no ano de 8300 | 87,1% | |
| Dorne vai com Aegon | 24,3% | 27,0% |
| Campina com o rei | 53,7% | 17,6% |
| Campina demora | 26,9% | 12,9% |
| Campina com Aegon | 10,7% | 9,2% |
| Kevan morre | não se aplica | 47,0% |
| Janelas de Aegon | 2,5 em média | 3,6 em média |

Três números são hipóteses minhas, não vêm do jogo: a Companhia está livre em 80% das conferências; em 8299 a guerra pelo Trono ainda dura quando a Campina escolhe; em 8300 ela chega em 40% das partidas. Os números da Campina dependem delas. Refazer com `ferramentas/simula_cadeias.py`.

## Limites

- Em 8300 a Campina só escolhe lado se Aegon chegar a lutar contra o Trono; antes disso ele luta contra Stannis.
- Se Daenerys fica muito tempo decidindo o caminho em Qarth, a marca do AGOT segura a invasão. A cadeia espera.
- Os textos de Dorne e da Campina falam por Doran e por Mace. Com outro senhor, esses eventos não aparecem.
