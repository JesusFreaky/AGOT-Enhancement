# Teste de uma hora (teste-18)

Um jogador, campanha nova, console aberto. Não misturar com o teste de desync em rede. Tempos de relógio são estimativa. `play` troca de personagem; `event` dispara em quem você controla. Os passos completos estão em `TESTE-CADEIAS.md`.

Salvar assim que cada campanha abrir: um save de 8299 e um de 8300. Cada parte começa carregando o save da data dela.

| Ordem | Parte | Tempo | Como começar | O que olhar |
|---|---|---|---|---|
| 1 | Casamento Vermelho | 8 min | 8299, Robb (`play 2059`). Ficar com Jeyne. `play 127`; em 20 dias, mandar o corvo a Tywin | Robb recebe o convite às Gêmeas. Se cair, a guerra do Norte acaba |
| 2 | Casamento Roxo | 8 min | 8299, Joffrey (`play 9316`). Aceitar Margaery. `event clash_of_kings.600`, anões, e o tio como copeiro | Joffrey morre ou escapa; Tyrion é preso; o jogo passa para Tommen |
| 3 | Motim e a volta do Jon | 10 min | 8300, Jon (`play 1002059`). Recusar Winterfell. `event for_the_watch.1`, mandar os navios, manter a decisão | Avisos antes dos punhais. Jon cai, segue comandante e volta em poucos dias com "Resurrected" |
| 4 | Norte | 7 min | 8300, Roose (`play 87`), medo. `play 80`, fingir, `event north_remembers.12`, chamar o Stark | Guerra de Porto Branco contra Roose, com Rickon Stark lá |
| 5 | Cersei | 8 min | 8300, `play 4190`, `event queens_trial.1`, denunciar Margaery. Depois, `event queens_trial.5` | Margaery presa; Cersei presa e depois solta; o rei continua vivo |
| 6 | Dorne | 5 min | 8300, `play 1`, `event dornish_plan.3`, contar tudo a Arianne | Filhas do Oberyn em 30 dias; decisão final em 75 |
| 7 | Jovem Griff | 10 min | 8300, `play 1`, `event young_griff.12`, mandar Arianne. Depois `play 7316`, `event young_griff.13`, deixar Kevan trabalhar | Arianne responde em 30 dias. Kevan morre ou escapa uns 25 dias depois |

**Em todas:** nenhuma janela com nome interno (`EVTDESC...`), botão vazio, janela repetida ou enxurrada no mesmo dia.

Se o tempo apertar, parar na parte 5.

## Só observador

Abrir 8300, digitar `observe` e deixar rolar um ano. Se sobrar tempo, repetir em 8299 por um ano e meio.

Olhar: o jogo não trava; em 8300 há um só exército dos Outros no dia 1 na regra normal; em 8299 Aegon desembarca uma vez só, em geral no começo de 8300, no Poleiro do Grifo.

No fim, fechar o jogo e guardar o save e a pasta `logs` antes de abrir de novo.
