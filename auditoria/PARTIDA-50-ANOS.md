# Partida de 50 anos (teste-7, Século de Sangue)

Modo observador, 23/12/2026. Início 7898.1.1; saves de 7940, 7945 e 7950 (só três ficam guardados). Pasta instalada conferida por hash: igual à teste-7. Cópia dos logs e saves em `saves/2026-12-23 teste-7 50 anos` (fora do git). A coluna de 7920 é de outra partida, com a teste-2: não há save desta partida antes de 7940, então a comparação mistura versão, data e acaso.

| | 7920 (teste-2) | 7940 | 7945 | 7950 |
|---|---|---|---|---|
| Vivos | 16.753 | 17.950 | 18.127 | 18.684 |
| Mortos guardados | 13.484 | 22.753 | 25.263 | 27.243 |
| Save (MB) | 30,6 | 36,3 | 37,6 | 39,2 |
| Devedores sem terra | 1.027 | 474 | 475 | 497 |
| Soma dessas dívidas | -17.247 | -5.001 | -4.723 | -5.114 |
| Septões convidados | 228 | 225 | 215 | 222 |
| "Cresceram juntos" | 13.312 | 14.112 | 15.276 | 16.238 |
| Condes com capelão | 35% | 39% | 42% | 44% |
| Duques com capelão | 36% | 48% | 46% | 50% |
| Outros vivos | 127 | 6 | 6 | 4 |
| Dragões vivos | 8 | 8 | 9 | 9 |

- **Save:** cresce perto de 0,3 MB por ano e não estabiliza. Os mortos são o motor: cerca de 500 a mais por ano, e 17.670 morreram há 20 anos ou mais. 14.548 não têm dinastia nem filho vivo. Vivos também sobem devagar. Nos últimos 5 anos, 2.374 adultos foram criados por evento ou pelo jogo (475 por ano), contra cerca de 290 nascimentos por ano.
- **"Cresceram juntos":** nenhum vínculo passa de 20 anos (na teste-2, até 99). O total ainda sobe devagar, junto com o número de jovens.
- **Dívidas:** caíram para menos da metade e ficaram estáveis.
- **Bosque de Winterwood:** intacto nos três saves. Harrenhal tem dono e mais construções.
- **Os Outros:** sem `cold_winds`; só os quatro personagens fixos ainda vivem.
- **Casas:** 45 das 668 casas com condado ou ducado em 7900 não têm ninguém vivo. Nenhuma das grandes casas de Westeros sumiu (Bolton tem 1 vivo).
- **Império de Volantis:** `e_new_valyria` se desfaz na morte de Marqelo Tagaros (7906.10.12) e `k_volantis` na de Laraquo (7928.4.24). Todos os vassalos ficam independentes (30 linhas no error.log). Lys ocupa o espaço, com 38 condados. Na teste-2 o império também não existia em 7920.
- **Stormlands:** 98 condados em 7920 e 105 em 7945. Em 7950, 31: o domínio se partiu na sucessão de 7949.11.27.
- **Guerras com 5 anos ou mais:** 4 em 7950. A maior é a incursão de escravos de Qohor contra Lys, desde 7933, sem combate desde 7942. O mod não tem regra que encerre guerra parada.
- **Marcas:** `flag_mysterious_conception` foi de 825 para 1.988. É posta no nascimento e nunca tirada; só um plano a lê. Peso pequeno.
- **Logs:** 1.855 linhas, contra 1.815 na partida curta da teste-3. As novas são as 30 de independência, 1 de nome sem cultura, 6 construções sem a anterior e poucas de rotina. Nenhuma aponta para código nosso. Sem sinal de travamento.
- **Sem conclusão:** epidemias, bancos e tropas não foram comparados a fundo.

Nenhum erro certo para corrigir no mod saiu desta partida.
