# O que o AGOT já tem de cada arco

24/12/2026. Lido nos arquivos, para 8299.3.3 e 8300.3.1. **Nada foi visto em jogo.**

| Arco | Quem está vivo | O que já existe | O que falta |
|---|---|---|---|
| **1. Jovem Griff** | Aegon e Connington nas duas datas. Harry Strickland comanda a Companhia | 8300: já começa na guerra das Terras da Tempestade, com Connington e escamagris; escolha de Dorne, pedido ao Trono (`feast_for_crows.14`, `.19`, `.20`). 8299: `invasions.1`, base de 40 anos, cai se o Trono está fraco | Connington só tem o traço, sem história. Nada discute se Aegon é verdadeiro |
| **2. Euron** | Euron, Victarion, Asha, Aeron nas duas datas. Balon só em 8299 | 8299: volta, morte de Balon, coroa (`clash_of_kings.90` a `.97`). 8300: já é rei e em guerra com a Campina. Victarion vai a Daenerys; o berrante só aparece no roubo do dragão (`feast_for_crows.5900`) | Assembleia com candidatos (sobraram só textos antigos), Vilavelha, Euron com o berrante |
| **3. Vale** | Robert Arryn e Harry nas duas. Lysa só em 8299. Sansa: em 8300 está com Mindinho, com outro nome | 8300: proposta de casamento com Harry e revelar Sansa (`.21` a `.27`) | Senhores Declarantes, saúde de Robert, queda de Mindinho. 8299: nada |
| **4. Coração de Pedra** | 8300: ela, Brienne, Jaime, Thoros, Lem. 8299: Catelyn e Beric vivos | Guerra e cercos da Irmandade, uma apresentação (`.70` a `.72`) | Brienne e Jaime, julgamentos dos Frey. Em 8299 Catelyn não vira Coração de Pedra |
| **5. Norte** | Rickon, Davos, Manderly e a falsa Arya em 8300. Robb só em 8299 | Davos acha Rickon (`.6` a `.10`): só com Stannis em guerra pelo Norte, média de 18 meses. Falsa Arya desfeita (`.13`), nossa cadeia do Norte | Manderly não pede nada a Davos. Em 8300 o testamento de Robb não existe. Em 8299 existe: Robb pode legitimar Jon (`clash_of_kings.40` a `.45`) |
| **6. Daenerys** | Ela, Barristan e Tyrion nas duas. Quentyn: nas duas, morre por evento | A maior cadeia do AGOT, até a travessia. Com Aegon em guerra e solteiro, ela pode propor casamento e aliança (`.61`, `.63`); senão ataca o Trono e Aegon recebe `invasions.100` | Uma Dança de verdade entre os dois e a dúvida sobre ele |
| **7. Varys e Kevan** | Os dois nas duas datas. Em 8300 Varys está com Aegon | Só aparecem em cadeias nossas (Tyrion, Septo). A morte de Kevan está no history de 8300.6.28, que nunca acontece | Tudo |
| **8. Os Outros** | - | 8300 já começa com a invasão ligada e exército em marcha. Avançam por eventos (média de 3 anos por região, menos contra reino fraco) e guerras de invasão. Atacam a Muralha em média em 5 anos. A tomada da Muralha, Winterfell, Ninho e outros sete lugares tem janela própria | O fim é seco: perderam as terras, acabou. Sem trégua, fome nem refugiados |
| **9. Grande Conselho** | - | Decisão `call_a_great_council` escolhe **herdeiro**, com o rei vivo. O interregno tem conselho próprio quando não há herdeiro (18 eventos). Independência existe por guerra | Conselho depois de guerra ou inverno |
| **10. Origem de Jon** | Jon e Howland Reed nas duas | Funciona, se a regra R+L=J está ligada: Howland conta se os dois se encontram, e há duas decisões, revelar e legalizar (`R+L=J_decisions.txt`). A IA quase não revela | Consequência entre os outros: só cartas |
| **11. Loucura** | Daenerys e Cersei nas duas | Só traços gerais (`lunatic`, `paranoid`, `cruel`) por eventos comuns. Nada próprio das duas, fora a cadeia da Cersei | Pressão que cresce com perdas |

## Achado: Outros em dobro no começo de 8300

Em `history/characters/winter.txt`, no bloco de 8300.1.1, os dois exércitos têm a mesma condição (`NOT hard`). Em 8299 o segundo pede `hard`. Resultado, pelo arquivo: na regra normal nascem os **dois** exércitos, e na difícil, **nenhum**. A regra difícil promete, no texto, o dobro de tropas; não há comentário nem outro evento que compense. É erro do AGOT, quase com certeza. Pela conta de limites, o normal nasce com 9 a 75 mil homens em vez de 3 a 25 mil. Corrigir enfraquece os Outros no normal, então foi para um commit próprio (teste-17), fácil de desfazer.
