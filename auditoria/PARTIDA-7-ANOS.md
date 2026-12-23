# Partida de 7 anos (versão publicada 1e3d62f, Século de Sangue)

Lido das cópias dos saves automáticos de 7900 e 7905 e dos logs. A pasta instalada era igual à versão do GitHub, não à teste-1. Os originais não foram tocados.

| | 7900.1.1 | 7905.1.1 |
|---|---|---|
| Tamanho do save | 19,7 MB | 24,5 MB |
| Personagens vivos | 14.148 | 16.613 |
| Personagens mortos guardados | 3.145 | 6.364 |
| Vivos nascidos na partida | 371 | 2.274 |
| Artefatos | 4.831 | 4.932 |
| Artefatos que são elos de meistre | 4.642 | 4.705 |
| Personagens com ouro negativo | 190 | 520 |
| Guerras ativas | 16 | 13 |
| Flags em vivos | 7.995 | 12.436 |
| Variáveis em vivos | 3.350 | 8.756 |
| Eventos pendentes | 1.392 | 1.487 |

- **Regiões cortadas:** nenhum dos 670 títulos cortados aparece no save.
- **Dragões:** 7 vínculos com dono, certos, uma vez por par. Vassarion e Aurion morreram juntos em 7898.7.17.
- **Brandon Stark (875059):** nascido em 7461, morreu em 7898.1.4, aos 437 anos, de morte natural.
- **Yinishar:** passou para `d_adakhakileki` depois da guerra de 7899 contra The Skahazadhan.
- **Guerras longas:** o saque de escravos de Lys em Dorne (desde 7898.5.31) e a de Ryos contra Pargo, de Hoat (desde 7899.7.1).
- **Registro:** 7.244 linhas, 5.411 delas de `negative_money`, em 347 personagens. O resto é quase igual ao teste do primeiro dia.

# Análise: população, dívidas, elos e guerras

Dois saves mostram a diferença, não provam tendência.

## População: 14.148 → 16.613 vivos (+2.465)

Entraram 4.663 (1.909 nascidos e 2.754 adultos gerados) e saíram 2.198. O history tem 1.516 vivos em 7898.1.1; quase todo o resto é gerado pelo jogo e por eventos.

- **Fato: padres convidados se acumulam.** Dos adultos gerados, 609 são septões da Fé dos Sete, criados pelo evento 73555 (decisão `employ_character`). Outros 584 têm formação de clero de outras fés; é provável que venham em boa parte do mesmo evento.
- A IA convida um padre a cada 180 dias ou mais enquanto não tem capelão. O padre chega, mas não assume: 186 das 253 cortes com septão convidado seguem sem capelão. Os septões convidados foram de 392 para 872, até 9 numa corte.
- Eles são criados com `set_immune_to_pruning`, então a limpeza do jogo não os remove. Os imunes à limpeza foram de 2.365 para 3.595.
- A decisão já é assim no AGOT. Por que a IA não os nomeia, não sei.
- A limpeza funciona para os outros: 987 das 2.198 saídas foram entre 30 e 39 anos, e ela começa aos 33 (`PRUNE_MINIMAL_AGE`), em cortes com mais de 15 (`COURT_PRUNE_SIZE`; 40 e 10 no jogo base).
- Não há sinal de estabilização: nascem cerca de 420 por ano e os imunes crescem cerca de 245 por ano.

## Dívidas: 190 → 520

- 445 não têm terra; 75 são donos de título. 319 devem até 10 de ouro e só 17 devem mais de 50.
- 62 devem exatamente 15, o preço do chá da lua (evento 400), que dá para tomar sem ter o ouro; 12 deles têm o modificador de aborto. 112 devem exatamente 5, valor que alguns eventos cobram de cortesãos sem conferir.
- Bancos pesam pouco: 83 têm empréstimo e 16 deles estão negativos. Nenhuma mudança nossa apareceu como causa.
- Exceção: Morio, de Braavos, foi de 27 para -592. Gasta 60 por mês e recebe 15; causa não encontrada.

## Elos de meistre: 4.705

348 donos, média de 13,5. Contam a corrente (6, 10, 12, 18 e 24 elos), dão 0,01 de prestígio por mês cada e são usados em decisões da sociedade. O bloco de artefatos inteiro tem 1,1 MB, 4,5% do save.

## Guerras longas

As duas têm exércitos em campo e trocaram de líder por sucessão, então não estão congeladas. A última batalha foi em 7900.7 (Lys e Dorne) e 7903.7 (Hoat). Os valores de paz da IA são iguais aos do jogo base: a relutância só some por completo em 120 meses.
