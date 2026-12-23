# Partida de 22 anos (teste-2, Século de Sangue)

Modo observador. Início 7898.1.1; saves de 7910, 7915 e 7920. Pasta instalada conferida por hash: igual à teste-2. Não há save anterior a 7910, porque só três ficam guardados. A partida de 7 anos (7900 e 7905) era da versão 1e3d62f.

| | 7900 | 7905 | 7910 | 7915 | 7920 |
|---|---|---|---|---|---|
| Vivos | 14.148 | 16.613 | 16.245 | 16.504 | 16.753 |
| Mortos guardados | 3.145 | 6.364 | 8.725 | 11.237 | 13.484 |
| Save (MB) | 19,7 | 24,5 | 26,3 | 28,6 | 30,6 |
| Septões convidados | 392 | 872 | 226 | 219 | 228 |
| Máximo por corte | 3 | 9 | 1 | 1 | 1 |
| Cortes com convidado e sem capelão | 190 | 177 | 140 | - | 120 |
| Devedores sem terra | 128 | 445 | 500 | 811 | 1.027 |
| Outros vivos | - | 7 | 6 | 58 | 127 |

- Dívidas: a educação aos 12 anos (`reeducation.20` > `.1` > `.15`) cobra do pai ou responsável 10, 20 ou 40 sem conferir o ouro. De 569 que se endividaram entre 7915 e 7920, 76% tiveram filho fazendo 12 anos no período; entre todos de 30 a 60 anos sem terra, 22%.
- Conselho: a primeira contagem (328 chanceleres) estava errada, porque conselheiro com terra aparece no save com `emp` igual a si mesmo. Contagem certa em 7920, de 778 senhores de condado para cima: chanceler 586, marechal 541, tesoureiro 538, espião 538, capelão 287. Reis: 95% em todos os cargos. Condes: 70 a 77%, capelão 35%. Duques: 58 a 70%, capelão 36%. Barões quase nunca têm conselho. O AGOT só aceita capelão com traço de sacerdote na Fé dos Sete e em outras religiões; o jogo base não pede isso. Causa das vagas com candidato apto: desconhecida.
- Títulos cortados: nenhum no save. `c_yinishar` tem dono.
- Erros novos: nenhum do nosso código. Sumiram os 347 avisos de `negative_money` e os 2 de região em `00_disease.txt`.
