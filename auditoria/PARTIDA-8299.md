# Partida de 8299 em observador (teste-11, 23/12/2026)

Saves de 8300.1.1, 8305.1.1 e 8310.1.1 e logs em `saves/2026-12-23 teste-11 8299` (fora do git).

## Fatos

- **Norte:** Robb casou com Roslin (cumpriu a promessa). A guerra de independência foi de 8298.12.20 a 8307.8.11. O Trono venceu: Joffrey tomou o Norte, executou Robb no mesmo dia e o k_north ficou com Barbrey.
- **Stannis:** perdeu as Terras da Tempestade para Shireen em 8303.9.22 e morreu em 8303.11.6. Joffrey tomou o k_stormlands em 8308.7.18.
- **Balon:** coroado em 8299.3.5, guerra contra o Norte com 40 mil mortos em 10 batalhas até 8305. Perdeu a coroa para Victarion em 8306.9.20.
- **Frey e Bolton:** Walder morreu em 8299.6.17 (depois Stevron e Edwyn). Roose segue vivo, vassalo do Norte.
- **Tywin** morreu em 8301.2.23.
- **Daenerys:** Meereen em 8302.5.21; em 8310 também tem Yunkai e Astapor. Os três dragões estão vivos.
- **Outros:** guerra aberta em 8299.3.4 e encerrada antes de 8305, com a marca `others_defeated`. Mance morreu em 8301.11.20.
- **Volantis:** eleição em 8302.3.16 (Malaquo para Doniphos). Aqui é reino, não império.
- **Regra das guerras paradas:** nenhuma guerra de cenário acabou por ela. As de Mance, dos Outros e de Stannis acabaram antes de completar os cinco anos de contagem; a do Norte teve vencedor; a de Balon caiu com a troca de rei.
- **População:** 10.550 vivos, 12.018 e 13.054 (cerca de 250 a mais por ano). Em 7900 a 7910: 13.635, 15.250 e 16.056 (cerca de 240).
- **Save:** 21,9 MB, 26,7 MB e 28,8 MB.
- **Dívida:** 56, 74 e 71 governantes; a maior é de 355 moedas.
- **Septões:** 326, 357 e 347. **Ruínas:** 101, 102 e 102.
- **Logs:** nenhum erro novo do Enhancement. As linhas novas são avisos de história e de prédios do AGOT.

## Erro achado e corrigido

Rhaegal e Viserion ficaram nas cortes de Qarth de 8300 a 8310, enquanto Daenerys conquistava a Baía dos Escravos. O evento da saída (`clash_of_kings.5200`) levava Belwas e Groleo, mas não os dragões. Agora leva. Falta testar em jogo.
