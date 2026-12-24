# Além da Muralha: mais acampamentos e templos (teste-26)

Sem teste em jogo. Exige campanha nova. Vale em todas as datas, porque entra no history desde o ano 1. Fonte: `ferramentas/povoa_alem.py` (pode rodar de novo).

## Antes e depois

Tropa: soma dos prédios de cada povoado, sem bônus de governante. Números de 8300.

| Região | Slots | Povoados | Templos | Tropa |
|---|---|---|---|---|
| Alto das Presas de Gelo | 2 → 4 | 2 → 2 | 0 → 0 | 850 → 850 |
| Baixo das Presas de Gelo | 7 → 10 | 3 → 7 | 0 → 0 | 1.275 → 1.725 |
| Costa Gelada | 3 → 8 | 2 → 6 | 0 → 1 | 910 → 1.378 |
| Thenn e Costa dos Arrepios | 6 → 12 | 3 → 9 | 0 → 2 | 1.319 → 2.029 |
| Floresta Assombrada | 6 → 15 | 3 → 12 | 0 → 4 | 1.675 → 2.758 |
| Águas de Leite e Punho | 6 → 11 | 4 → 9 | 1 → 2 | 1.205 → 1.785 |
| Durolar | 6 → 10 | 3 → 7 | 0 → 2 | 1.075 → 1.560 |
| Rios de Gelo | 3 → 6 | 2 → 4 | 0 → 0 | 850 → 1.075 |
| **Total** | **39 → 76** | **22 → 56** | **1 → 11** | **9.159 → 13.159** |

Na mesma conta: a Muralha tem 14.707 e o Norte 97.805.

## Como foi feito

- 24 acampamentos e 10 bosques sagrados. Sobra ao menos um slot livre em quase todo condado.
- Acampamento é do tipo castelo: é como o AGOT representa os selvagens, e o governo deles não aceita o tipo tribo.
- Acampamento novo é um "Small Camp", com metade da tropa. A IA não ergue quartel nele; o jogador pode.
- Donos: o jogo gera um chefe ou sacerdote por povoado ao montar a campanha, com a cultura e a fé do lugar, como o AGOT já faz (conferido no save: Helya, do templo do Punho, é selvagem e segue os Deuses Antigos). Entram 34 governantes e perto de 35 pessoas nas cortes deles. O save de 8300 já tem 964 barões assim.
- Nomes: primeiro as baronias que o AGOT já tinha definido e deixado vazias; o resto é novo, em inglês.

## Os Outros

Desde a teste-27, os Outros arrasam os 34 povoados novos ao tomar a província (`ae_others_raze_effect`, chamado no fim da guerra deles e em `cold_winds.4`). A terra conquistada rende a eles os mesmos 22 povoados e 9.159 de tropa da teste-25; na teste-26 seriam 56 e 13.159. As condições de tamanho voltaram aos números do AGOT. O exército inicial deles não depende de povoados. Antes de cair, os selvagens têm um pouco mais de tropa para resistir.

A invasão de Mance, a Patrulha, os eventos de peste, de ruína e os trabalhos do conselho não travam com os números novos. Valíria não foi tocada.
