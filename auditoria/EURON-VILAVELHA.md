# Euron e Vilavelha

Cadeia de 24 eventos (`events/crows_eye_events.txt`) em 8299 e 8300. Só inglês. **Nada foi testado em jogo.**

A volta do Euron (`clash_of_kings.90` a `.97`) continua igual. Só entrou uma chamada depois que ele mata Balon. Euron só mata Balon em um terço das partidas, porque o AGOT dá peso igual a três escolhas.

## A assembleia (8299)

O AGOT já passa a coroa por votação no momento em que Balon morre. A assembleia vem depois e pode mudar o resultado.

| Evento | Dia após a morte | Quem decide | O que acontece |
|---|---|---|---|
| `.1` | 6 | Novo rei | Aceitar a assembleia, ou recusar e dar uma pretensão a Euron |
| `.2` | 16 | Euron | Um tripulante sopra o berrante e morre, ele mesmo sopra, ou abre as arcas |
| `.3` | 18 | Asha | Paz e terra, acordo com Victarion, ou não concorrer |
| `.4` | 22 | Victarion | Concorrer, apoiar Asha, ou calar |
| `.5`, `.6` | 31 | - | Sorteio com peso das escolhas; o eleito recebe a coroa, Pyke e os vassalos |
| `.7`, `.9` | 35 | Quem perdeu | Aceitar ou guardar uma pretensão |
| `.8` | 36 | Asha, se Euron vence | Fugir para Harlaw, ficar, ou tentar matá-lo |
| `.10` | 122 | Euron rei | Invadir a Campina ou só saquear |

Um jogador só arrisca a coroa se tiver outro condado além de Pyke. Sem isso, a opção não aparece, para não acabar a partida. Quando o rei muda, as guerras de conquista do antigo rei acabam em paz branca.

## O ataque (8300, dia 25; em 8299, 50 dias depois do começo da guerra)

| Evento | Dia | Quem decide | O que acontece |
|---|---|---|---|
| `.11` | 25 | Euron | Mandar Victarion a Daenerys, levar tudo a Vilavelha, ou parar |
| `.12` | 28 | Victarion | Ir e trair, ir e obedecer, ou não ir |
| `.13` | 60 | Leyton | Corrente no porto, vela de vidro, ou carta a Jardim de Cima |
| `.14` | 68 | Mace | Chamar a frota Redwyne, mandar homens, negar, ou pedir navios a Aegon |
| `.21` | 98 | Victarion | Quem vai soprar o berrante: escravos, ele mesmo, ou ninguém |
| `.15`, `.16` | 105 e 117 | Euron | Sacrifício, ataque de noite, ou o vinho da Árvore |
| `.17`, `.18`, `.19` | 118 a 123 | Leyton, Euron, Mace | Cidade saqueada, porto queimado, ou ataque repelido |
| `.20` | 225 | Quem prende Asha | Soltar, manter presa, ou vender ao tio |
| `.23`, `.24` | 60 dias depois de solta | Asha e Euron | A lei de Torgon: segunda assembleia, que pode derrubar Euron |

O saque não muda o dono de Vilavelha. A guerra e os cercos continuam os do AGOT.

## O preço do berrante

- **Tripulante ou escravos:** outros morrem, e custa piedade.
- **Quem sopra em pessoa:** pulmões queimados para sempre. Victarion da IA morre em 70% das vezes depois de tomar o dragão; um jogador sobrevive.
- **Jogado ao mar:** ninguém rouba dragão com ele.

Aeron, Garth Hightower e Victarion só morrem aqui se forem da IA.

## Ligações

- **Daenerys:** se Victarion não parte, `feast_for_crows.59` não acontece. A chance de o dragão ir para Euron, no roubo do AGOT, era 40%. Passa a 12% se Victarion decidiu trair e a 60% se obedece.
- **Jovem Griff:** a Campina ocupada com os homens de ferro demora mais a escolher lado. Se culpa o Trono ou pede navios a Aegon, fica mais perto dele.
- **Stannis:** pode soltar Asha para ela disputar as ilhas.

## Simulação (40 mil partidas, só IA)

- **8299:** a assembleia acontece em 28,7%. Euron vence em 16,3%, Asha em 6,1%, Victarion em 5,4% e o rei já sentado em 1,0%.
- **8300:** Vilavelha resiste em 40,9%, perde o porto em 23,9% e é saqueada em 11,9%. No resto, não há ataque. Victarion parte em 55,2%. Asha derruba Euron em 6,3%.
- **Janelas em 8300, em média:** Euron 3,0; Leyton 1,7; Victarion 1,2. No pior mês, Euron recebe duas.

A simulação supõe que a guerra da Campina ainda corre no dia 117. Se ela acabar antes, não há ataque, e os números de Vilavelha caem.
