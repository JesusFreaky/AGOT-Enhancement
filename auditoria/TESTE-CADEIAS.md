# Teste das cadeias novas pelo console

Um jogador, com a versão do develop instalada. **Não misturar com o teste de desync.** Em cada parte, salvar antes do passo 2. `play` troca de personagem, e `event` dispara no personagem que você controla.

## A. Casamento Roxo (8299, Joffrey, 9316)

1. Aceitar Margaery quando a carta chegar.
2. `event clash_of_kings.600`. Escolher os anões.
3. Em 30 dias vem a festa. Escolher o tio como copeiro. Se não houver veneno, carregar e repetir.
4. Joffrey morre: o jogo passa para Tommen, e em 3 dias Tyrion é preso.
5. `play 190`: em 5 dias chega o julgamento.

**Certo se:** Tyrion está preso, a carta do Oberyn chega a Dorne (`play 1`) e nenhuma janela mostra nome interno.

## B. Norte contra os Bolton (8300, Roose, 87)

1. Em 30 dias chega a janela sobre o Norte. Escolher medo.
2. `play 80`. Em 15 dias, fingir. Depois `event north_remembers.12` e chamar o Stark.
3. Esperar 13 dias.

**Certo se:** Porto Branco está em guerra com Roose, Rickon está em Porto Branco com o nome Stark, e outros senhores entraram ou ficaram.

## C. Motim da Patrulha (8300, Jon, 1002059)

1. Começar com Jon e recusar Winterfell.
2. `event for_the_watch.1`. Mandar os navios.
3. Em 20 dias, confiar nos irmãos. Em mais 20, manter a decisão.
4. Se o motim não vier em 35 dias: `event for_the_watch.5`.
5. Escolher Longclaw. Carregar e repetir até Jon cair. Em 1 dia vem uma janela, e em 4 dias ele volta.
6. Para ver a morte: carregar, `kill 2002994` e repetir.

**Certo se:** cada janela traz a chance em palavras, Jon continua comandante enquanto está caído, volta com o traço "Resurrected" e sem o de viagem. Sem Melisandre, ele morre, e você passa a jogar com o novo comandante.

## D. Cersei e o Alto Pardal (8300, Cersei, 4190)

1. `event queens_trial.1`. Denunciar Margaery. Em 15 dias ela deve ser presa.
2. Esperar uns 50 dias. Se o Alto Septão não chamar Cersei: `event queens_trial.5`.
3. Ir ao Septo. Se ninguém pagar por ela, em 25 dias vem a janela da cela. Escolher a caminhada.
4. Em 15 dias Qyburn mostra o mapa. Guardar o segredo.
5. Em 20 dias vem o acerto de contas. Salvar, ver a opção do fogovivo e, se quiser, usar.

**Certo se:** Margaery sai da cela quando Cersei é chamada, Cersei sai depois da caminhada, e o rei continua vivo no fim.

## E. O plano de Dorne (8300, Doran, 1)

1. `event dornish_plan.3`. Contar tudo a Arianne.
2. Esperar 25 dias. Se o Trono escrever, responder.
3. Em 30 dias do passo 1 vêm as filhas do Oberyn. Dar uma tarefa a cada uma.
4. Em 75 dias do passo 1 vem a decisão final. Escolher a paz.

Em 8299, com Doran: `event dornish_plan.1` e esperar no rio. Repetir e coroar Myrcella.

**Certo se:** Nymeria vai para Porto Real, a aliança com o Trono aparece se ele aceitar, e, ao coroar Myrcella, ela ganha a pretensão ao Trono de Ferro.

## F. Casamento Vermelho (8299, Robb, 2059)

1. Na primeira janela, ficar com Jeyne.
2. `play 127`. Em 20 dias chega a ofensa. Mandar o corvo a Tywin.
3. Esperar uns 15 dias. Confirmar a armadilha. Se Tywin recusar, carregar e repetir.

**Certo se:** Robb recebe o convite e, se cair, a guerra do Norte termina.

## G. Novidades da teste-16 (8300)

1. **Septo:** com Cersei, `event queens_trial.11`. Em 7 dias vem a cidade. Ficar com Cersei e ver a Campina sair ou o rei decidir em 35 dias.
2. **Jon:** com Jon, seguir a parte C até ele voltar e esperar 45 dias.
3. **Testamento:** com Jon, depois de Stannis perder ou fazer paz, `event north_remembers.21`. Aceitar. Em 10 dias Porto Branco decide.
4. **Davos:** com Manderly (80), `event north_remembers.18`.

**Certo se:** a Campina fica independente quando sai, Jon aparece com "Hollow", a Patrulha tem novo comandante quando ele parte, e o título de Deep Lake some no fim da guerra.

## H. O Jovem Griff

1. **8299, Trono (9316):** `event young_griff.1 125009`. Em 10 dias vem o sinal, se a Companhia escolher partir. Em 45 dias, o desembarque.
2. **8300, Aegon (125009):** esperar 60 dias. Se Connington esconder a doença, vem a janela das luvas. Em 110 dias, a carta sem nome.
3. **8300, Doran (1):** `event young_griff.12`. Mandar Arianne e esperar 30 dias.
4. **8300, Trono (Tommen, 7316):** `event young_griff.13`. Deixar Kevan trabalhar. Em 20 dias Varys age; em mais 5 chega a notícia.

**Certo se:** Aegon desembarca uma vez só, no Poleiro do Grifo, Connington recebe o castelo, a janela da Arianne vem depois da carta, e Kevan aparece morto por Varys ou vivo com o texto do atentado.

## I. Sansa no Vale (8300)

1. `play 94043`, `event alayne.1`. Pagar Lyn. Em 35 dias, `play 9266059`: a lição.
2. Voltar a Mindinho. Em 75 dias do passo 1, continuar a dose.
3. `play 94068`: em 120 dias, contar os celeiros; em 290, acusar.
4. `play 94043`: em 5 dias, responder. Carregar e repetir até ver a queda e a vitória.

**Certo se:** na queda, Mindinho é preso e Sansa vai para Pedra Rúnica. Ao dizer o nome, ela vira Stark com pretensão ao Norte.

## J. Coração de Pedra (8300)

1. `play 250159`, `event stoneheart.1`. Em 45 dias, escolher espada ou corda.
2. `play 3190`: em cerca de 30 dias, ir com Brienne e falar na gruta.
3. `play 250159`: em 1 dia, a sentença. Carregar e repetir com as três opções.
4. Em 230 dias do passo 1, o casamento. Atacar sob o teto.

**Certo se:** o Trono recebe a notícia certa (Jaime morto ou vivo), só os Frey da IA morrem, e a Irmandade tem novo líder se ela descansar.

## K. Euron e Vilavelha

1. **8299, Euron (2107), pelo observador:** depois da morte de Balon, passar para o novo rei com `play` e o ID dele. Em 5 dias, aceitar a assembleia. O resultado sai 25 dias depois. Se Balon não morrer, `play 2107` e `event clash_of_kings.90`, primeira opção.
2. Carregar e repetir até ver Euron, Asha e Victarion ganharem.
3. **8300, Euron (2107):** esperar 25 dias. Mandar Victarion. Em 80 dias, a noite antes de Vilavelha; em mais 12, o ataque.
4. **8300, Leyton (285):** 60 dias depois do início, as velas; no fim, o resultado.
5. **8300, Victarion (3107):** só pelo console, `event crows_eye.21`.
6. **8300, Euron:** `play 7107` e `event crows_eye.23`; voltar a Euron e responder.

**Certo se:** o eleito fica com o título das Ilhas de Ferro, Pyke e os vassalos; a guerra de conquista do rei que caiu acaba; Vilavelha mostra um só resultado, com o modificador certo na província.

## L. Daenerys (8300, 77041)

1. `play 77041`, `event second_dance.1`. Em 12 dias, a primeira escolha; as outras vêm até o dia 235.
2. Escolher sempre o fogo e olhar o modificador da sombra. Carregar e repetir com escolhas brandas.
3. Ganhar ou perder a guerra pelo Trono: em 20 dias vem a resposta.

**Certo se:** a sombra sobe e desce com as escolhas, a guerra é declarada por ela e nenhuma etapa aparece duas vezes.

## M. A Longa Noite (8300)

1. `play` no dono de `d_winter` (999000666) e `event long_night.1`. Precisa da invasão começada (marca `cold_winds`).
2. `play 1002059`: no dia seguinte, a prova. Mandar o morto. Em 80, 130, 190 e 250 dias, as outras etapas.
3. `play 80`, ou o senhor de um reino: a carta chega em 25 ou 45 dias.
4. A queda: `play 999000666`, `event long_night.20`. Olhar Norte (5 dias), Rios (30), Vale (35), Campina (45).
5. Em 160 dias, `play 1002059`: o preço antigo.

**Certo se:** a carta fala da prova escolhida, cada senhor recebe uma só, e os modificadores aparecem.

## N. O Grande Conselho (8300)

1. Depois da parte M (ou da L), `event council_dawn.1` em qualquer personagem.
2. Trono: em 10 dias, aceitar o Conselho. Em 60, `play` em um senhor de reino e votar.
3. Em 105 a 111 dias, ver o eleito e a resposta do Trono. Carregar e repetir com ceder e com lutar.
4. Em 190 dias, a janela do fim.

**Certo se:** ao ceder, o eleito fica com o Trono, Porto Real e os vassalos, e quem cedeu guarda o resto; ao lutar, começa uma guerra só; se Jon comandava a Patrulha, o herdeiro dele fica com a Muralha.

Se algo falhar, mandar o save e a pasta `logs` antes de reabrir o jogo.
