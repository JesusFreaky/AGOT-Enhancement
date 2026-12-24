# Testes

Houve partidas de observação em single player (7 e 22 anos, em versões anteriores) e uma olhada no primeiro dia da versão atual. Os casos abaixo não foram executados um a um, e nada foi testado em multiplayer.

| Caso | Procedimento | Aceitação |
|---|---|---|
| T01 | `python ferramentas/manifesto.py --conferir "mod/AGOT Enhancement" BASELINE_MANIFEST.json` na v0.1.0 | Nenhuma diferença |
| T02 | Abrir o jogo só com o AGOT Enhancement e chegar ao menu | Sem travar; guardar o error.log |
| T03 | Iniciar em cada data de início e rodar 1 ano | Sem travar; comparar o error.log com o do AGOT original |
| T04 | Medir 365 dias na mesma velocidade, 3 vezes, base e develop | Comparar medianas |
| T05 | Campanha longa (50 anos ou mais) | Sem travar; registrar tempo e população |

Registrar: commit, versão do jogo, DLCs, data de início, tempos, resultado e log. Usar cópias dos saves.

## Etapas 1 a 3 (campanha nova obrigatória)

| Caso | Procedimento | Aceitação |
|---|---|---|
| T06 | Iniciar em 7898, 8129 e 8299 e abrir o mapa a leste das Bone Mountains, Sothoryos, Naath e Ilhas Basilisco | Tudo inacessível, sem exército nem dono |
| T07 | Nas mesmas datas, ver a árvore de Stark, Lannister, Martell e Durrandon/Baratheon e as linhagens | Sem antepassados de milênios; linhagem com membros vivos |
| T08 | Em 8096 e 8106, escolher Dorne; em 8129, Horn Hill | Mara, Qoren e Alan Tarly, vivos |
| T09 | Ver a religião de um seguidor de R'hllor e a rota do Extremo Oriente | Myr sagrada; rota começando em Yinishar e Saaleq |
| T09b | Abrir o mapa das Bone Mountains e o mapa de reinos de jure | Kayakayanaya, Samyriana e Bayasabhad inacessíveis; Yinishar em The Skahazadhan; sem Hyrkoon |
| T10 | Rodar 5 anos em cada data | Sem travar; guardar o error.log |
| T12 | Iniciar com um dornês gordo ou doente; organizar um torneio regional | Retrato certo; eventos de comida e de festa aparecem |
| T13 | Abrir o jogo várias vezes e ver as telas de carregamento, retratos de Outros e bandeiras | Imagens normais, sem quadro rosa ou vazio |
| T14 | Observar um banco com reserva baixa por alguns anos | Só some sem empréstimos a receber; a sede pode fundar outro |
| T15 | Começar Harrenhal e observar 10 anos, com e sem ouro | Uma etapa a cada 1 a 3 anos; sem ouro, espera sem criar dívida |
| T16 | Tocar o Berrante, tentar o elixir duas vezes, trocar de partido em Volantis com menos de 250 | Risco avisado; segunda tentativa e troca bloqueadas com aviso |
| T17 | Dar casa cadete a uma bastarda solteira e casá-la matrilinearmente; observar colônias da IA por 20 anos | Casa, brasão e filhos certos; no máximo uma colônia por vez |
| T18 | Rodar 20 anos em modo observador e contar, no log de mensagens ou nos saves, eventos espaçados comuns (amizades, luto, carreira religiosa) | Continuam ocorrendo; nenhum em massa no mesmo dia |
| T19 | Convocar torneio comum, de arco e luta do Norte, e entrar em guerra antes do início | Cancela, devolve o ouro, e depois o anfitrião volta a receber convites |
| T20 | Alquimista com transmutação e 500 de ouro: tentar a espada, depois tentar de novo | Cobra 500, mostra 10%, e a opção some por 10 anos |
| T21 | Criança suspeita de ser troca-peles, passar 5 anos | No máximo um animal por ano, sem vários avisos no mesmo dia |
| T22 | Abrir a tela de sociedades e a lista de decisões de dragão | Sem a loja de Hyrkoon, sem erro no error.log; o texto dos dragões cabe na tela |
| T23 | Ver uma IA com espada valiriana e mais de 200 de ouro por alguns anos | Pode reforjar; não repete antes de 10 anos |
| T25 | Século de Sangue: aba Relations de Aenar e Elaena, com o jogo pausado no dia 0 e depois a cada dia | Anotar em que dia Terrax e Balerion aparecem (no dia 0 não apareceram) |
| T24 | Chamar o evento 250281 pelo console com 2.600 de ouro: examinar e comprar | Cobra 50 e depois 2.500, sem dívida |
| T26 | Single player, 7898 e 8299: ver meistre e sacerdote com o jogo pausado no dia 0; rodar até o dia 10 | Os dois já contratados no dia 0; proclamações no dia 3; guilda dos alquimistas com membros no dia 2. **Parcial, 23/12/2026 (teste-7, 7898, Winterfell):** Arthur mostrou meistre e sacerdote nos cargos e a proclamação no dia 3. Faltam os alquimistas, 8299 e chegar ao dia 10 |
| T27 | Multiplayer em 7898, regra das famílias em Completas, depois Reduzidas e Desligadas; repetir em 8300. Conferir a regra no lobby dos dois e rodar até o dia 5, sem salvar | Sem desync; meistre e sacerdote no dia 1, uma vez só para cada jogador |
| T28 | Templo com bosque e 4 ou mais construções: escolher a extorsão da Igreja | Bosque intacto; duas outras construções a menos; templo só com bosque não aparece como alvo |
| T29 | Mundo aleatório: olhar o mapa de culturas | Nenhuma cultura de Yi Ti, Leng, Moraq, Naath, Jogos Nhai ou Terras das Sombras |
| T30 | Observador por 20 anos ou mais: comparar o save com o de 7920 da teste-2 | Menos relações "Grew up together" e save menor; cortesãos ainda trocam de corte e assassinos ainda recrutam. **Feito em 23/12/2026 (teste-7, 50 anos):** vínculos duram no máximo 20 anos, mas o total e o save ainda crescem (`auditoria/PARTIDA-50-ANOS.md`) |
| T31 | Aceitar a missão da espada (ambição de aço valiriano, evento `wikid.1`) e matar o personagem pelo console no meio da viagem; com o herdeiro, pegar a mesma ambição e chamar `wikid.1` | O velho do mapa pode voltar a aparecer; sem erro no error.log |
| T32 | Na missão, intimidar os piratas (diplomacia 12 e saber sinais navais, ou levar o marinheiro) e chegar à traição | A conversa mostra a opção de ter enganado os piratas |
| T33 | Abrir 7898 com Qohor ou outro governante, 8195 com Daemon, 8106 com Daemon, 8299 e 8300 com Daenerys | Nenhuma janela de introdução; Daemon Blackfyre com três exércitos em Harrenhal; Daemon Targaryen com tropas e frota; Daenerys em Qarth com a coroa (8299) e com tropas em Meereen (8300) |
| T34 | Clicar nos 22 cenários do menu, nas duas telas | Descrição inteira dentro da caixa |
| T35 | Observador por 20 anos ou mais (teste-9) | Nenhuma guerra de incursão ou conquista entre IAs passa de 6 anos sem combate; guerras com jogador, de independência e civis seguem normais |
| T36 | Teste-10, Volantis: (1) fechar e abrir o jogo, escolher 7898 sem clicar em outro cenário, começar com qualquer governante fora de Volantis e pausar; o dono tem de aparecer como "Triarch", não "Emperor"; (2) clicar em Volantis e conferir o império New Valyria com Marqelo Tagaros; (3) abrir o console, digitar `kill 100174603` e fechar; (4) deixar passar 3 dias e pausar; (5) olhar o império e os vassalos; (6) matar o novo dono do mesmo jeito, com o id dele, e repetir | New Valyria tem dono, a lei é a eleição de patrícios e os vassalos continuam sob ele, nas duas vezes. Se o título sumir, copiar `error.log` antes de reabrir o jogo. **Sem o conserto (teste-7, 23/12/2026):** a falha se repetiu; o império sumiu em 7898.1.3, e Vhalaso ficou só com o reino. **Teste-10, 23/12/2026:** inconclusivo; Marqelo começou como "Emperor", o filho herdou tudo e não houve eleição (`auditoria/MENU.md`). **Teste-10, segunda vez, 23/12/2026: funcionou.** Com `kill` uns 5 dias depois do começo, Stalleno Havonar foi eleito; New Valyria sumiu e voltou para ele em 10 First Moon, com 31 vassalos. O mapa ainda mostrava "Volantis" nesse momento. **Segunda vez sem console:** em 7906, Donicho morreu, Jasporio foi eleito, o império sumiu e voltou no dia seguinte. Em 7910 está de pé, com 14 vassalos diretos |
| T37 | Observador por 5 anos na teste-10 | Donos de ruínas ficam com a mesma esposa, sem filhos, e as cortes de ruínas param de encher |
| T38 | Teste-12, Casamento Vermelho: roteiro em `auditoria/CASAMENTO-VERMELHO.md` | Os convites chegam na ordem; Robb pode recusar, sair, lutar ou se render; a guerra do Norte acaba se ele cai e continua se escapa |
| T39 | Teste-12, 8299 em observador por 10 anos | Exércitos da IA de cerca de 10 mil; menos perda na montanha; os três dragões com a Daenerys depois de Qarth |
| T40 | Teste-12: tentar contratar banqueiro, casamento de luxo, divórcio e outra esposa sem ter o valor | O botão fica bloqueado e a dica mostra quanto falta ter; a IA continua casando |
| T41 | Teste-13: C, Z e números nas janelas; digitar um nome com C em evento, busca, chat e console | C confirma, Z recusa; digitar C num campo de texto não confirma nada |
| T42 | Teste-13: tooltips, eventos, menus e descrições dos bookmarks | Texto cabe nas caixas e os acentos aparecem |
| T43 | Teste-14, campanha nova em 8299 e em 7898: Ny Sar, Skane, Ghozai, Sar Mell, Chroyane e os castelos vazios da Muralha | Continuam em ruína, com dono sem nome e sem suserano; nenhum vira terra comum depois de um mês |
| T44 | Casamento Roxo: roteiro em `auditoria/CASAMENTO-ROXO.md` | Cada carta chega a quem deve; Tyrion é preso, julgado e não herda o Oeste ao matar Tywin |
| T45 | O Norte se lembra: roteiro em `auditoria/NORTE-BOLTON.md` | A guerra começa entre Porto Branco e o senhor Bolton; se o Stark vence, fica com o Norte e Winterfell |
| T57 | Teste-19, campanha nova em 8299 e em 8300, um ano no observador | Nenhum erro novo no `error.log` com `alayne`, `stoneheart` ou `crows_eye` |
| T56 | Teste-19, consertos: (1) 8299, com Euron rei das Ilhas de Ferro, independente e em paz, `event crows_eye.10`, primeira opção; (2) 8299, Joffrey, trocar o nome da casa quando `clash_of_kings.501` oferecer e seguir o Casamento Roxo | (1) A guerra contra a Campina começa na hora, com Euron no ataque; em 50 dias começa a cadeia de Vilavelha. (2) A cadeia segue até o julgamento do Tyrion |
| T55 | Euron e Vilavelha, parte K de `auditoria/TESTE-CADEIAS.md` | O eleito fica com a coroa, Pyke e os vassalos; Vilavelha tem um só resultado; o berrante cobra o preço |
| T54 | Sansa no Vale e Coração de Pedra, partes I e J de `auditoria/TESTE-CADEIAS.md` | Cada cadeia passa no seu "certo se" |
| T53 | Teste-18: roteiro de `auditoria/TESTE-1-HORA.md` | Cada parte passa no seu "certo se" |
| T52 | O Jovem Griff, parte H de `auditoria/TESTE-CADEIAS.md` | Um só desembarque, no Poleiro do Grifo; as janelas chegam; Kevan morre ou escapa |
| T51 | Teste-17: 8300, regra dos White Walkers normal e depois difícil | Um só exército dos Outros em Shivering Forest no dia 1; o da difícil é o dobro |
| T50 | Teste-16: parte G de `auditoria/TESTE-CADEIAS.md` | O reino reage ao Septo; Jon volta mudado; Jon sai da Patrulha e fica com o Norte, ou preso |
| T49 | Teste-15, campanha nova em 8299 e em 8300, um ano no observador | Nenhum erro novo no `error.log` com os nomes das cadeias |
| T48 | O plano de Dorne, parte E de `auditoria/TESTE-CADEIAS.md` | Cartas, prisões, aliança e pretensão da Myrcella funcionam |
| T47 | Cersei e o Alto Pardal, parte D de `auditoria/TESTE-CADEIAS.md` | Prisões, saídas e o acerto de contas funcionam; o rei continua vivo |
| T46 | Motim da Patrulha, parte C de `auditoria/TESTE-CADEIAS.md` (as partes A e B resumem T44 e T45) | Jon recebe avisos antes; com Melisandre na Muralha ele sempre volta; sem ela, morre e há outro comandante |
| T11 | Partida em rede do zero até o dia 5, sem salvar, em duas datas | Sem desync. Se houver, copiar logs e OOS de cada pessoa antes de reabrir o jogo |

## Teste-20 a teste-25 (campanha nova obrigatória, só o T-30A executado)

| Caso | Procedimento | Aceitação |
|---|---|---|
| T-30A | Campanha nova em 3/3/8299, modo observador, até o fim de 8299 | **Passou em 24/12/2026 (teste-25, até 8311).** O jogo passa de maio sem fechar |
| T-31A | Campanha nova em 8299, observador, 10 anos; medir com `mede_partida.py` | Círculo com 8 ou mais membros, todos de além da Muralha ou dos deuses antigos; ordem de cavalaria com 30 ou mais |
| T-30B | Personagem com terra, marcial 6 ou mais e sem traço de comando: escolher "Learn to Command" e depois ganhar um traço de comando | A ambição se cumpre e abre a janela do prêmio; quem já tem o traço não a vê na lista |
| T-29A | Pôr os cinco traços pelo Ruler Designer e olhar a tela do personagem | Ícones do mesmo tamanho e estilo dos do AGOT, sem borda cortada |
| T-29B | Abrir as decisões, a lista de ambições e a tela das duas sociedades | Cada ícone no seu lugar; o símbolo apagado aparece só onde o AGOT também apaga; a parede da cavalaria sem mancha no meio |
| T-29C | Olhar a janela de linhagem de quem funda a do troca-peles ou a do sangue verde | Pano com a pata ou com o represeiro |
| T-28A | Membro da ordem, jogador: fazer um torneio local e olhar o botão depois de 3 anos | O botão volta em 3 anos; fora da ordem, só em 10 |
| T-28B | Mestre da ordem, duque de um reino independente: "A Tourney in the Order's Name", depois o torneio, opção grande | A opção aparece; chegam cavaleiros de outros reinos em paz; quem está em guerra não vem |
| T-27A | Ter um escudeiro ou pajem de outra casa e matar o mestre pelo console; esperar um ano | O menino volta para a corte do pai ou da mãe |
| T-27B | Pedir escudeiro à ordem e matar o pai antes da resposta | Em 60 dias a fama gasta volta e o botão é liberado |
| T-27C | `event ko.23` e mandar o rival para a prisão antes de 2 dias | Nenhum duelo; 100 de fama de volta |
| T-27D | `event af.201` com menos de 20 de ouro | A opção de 20 de ouro não aparece |
| T-27E | Roteiro de `auditoria/TESTE-1-HORA-T23.md` | Cada parte passa em "O que olhar" |
| T-27A | Observar 8299 por 2 anos, mais de uma vez | Joffrey morre na maioria das festas; Robb cai em perto de metade das partidas; depois abrem Cersei e o Norte contra os Bolton |
| T-27B | Regra dos Outros ligada: olhar uma província além da Muralha logo depois que eles a tomam | Somem só os acampamentos e bosques novos; a capital e os povoados antigos ficam; o jogo não fecha |
| T-26A | Ruler Designer: marcar traços bons, atributos altos, filhos | A idade não sobe; só as marcas de idade a mudam |
| T-26B | Marcar +10 e +5 e começar | O personagem tem 31 anos e as marcas somem no segundo dia |
| T-26C | Marcar "More Options" | No segundo dia abre o menu; ouro, fama e tropas chegam; ao fechar, não volta |
| T-26D | Em MP, dois jogadores criam personagem com "More Options" | Cada um vê só o seu menu e não há dessincronização |
| T-25A | `play` num conde, escolher o foco de governo; usar "Hear Petitions" | Um caso com janela em 1 dia; o botão volta em 2 anos |
| T-25B | Foco de negócios, 100 de ouro, "Send a Ship East" com grão | Em meio ano a capital tem a reserva de inverno |
| T-26E | 8300: olhar os condados além da Muralha, e repetir em 7898 | Acampamentos e bosques com dono selvagem dos Deuses Antigos; slots livres como na tabela; nenhum barão de outra fé |
| T-26F | Abrir o Círculo do Represeiro em 8300, e de novo depois de 6 anos | Perto de 15 membros, só Deuses Antigos, com nortenhos e selvagens; ninguém de outra fé entra |
| T-26G | Observar 10 anos com a regra dos Outros ligada e medir com `ferramentas/mede_ia.py` | Selvagens não tomam a Muralha sozinhos; os Outros avançam no ritmo de antes; menos cargos vagos e ouro parado |
| T-25C | Abrir a lista de ambições | As novas aparecem com ícone, texto e condição legível |
| T-25D | Escolher "Owe Nobody" com dívida e pagar | A ambição termina e a janela dá duas escolhas |
| T-24A | 8300, `play` num duque cavaleiro dos Sete Reinos, abrir sociedades, pedir entrada na ordem | A pergunta do velho chega em 5 dias; dá para entrar; fundo e símbolo aparecem |
| T-24B | Na ordem: treinar, encomendar arma, `event ko.23` | Meio ano de treino; a peça chega em meses; o rival luta sem morte e vem `ko.25`, `ko.26` ou `ko.27` |
| T-24C | `event ko.100`, `ko.120`, `ko.67` | Missão aparece no painel; escolhas mostram só as frases; a última porta dá o traço |
| T-24D | Com filho de 7 a 14 anos sem tutor: "Send to Serve a Knight" | Até três nomes; se aceito, o menino vai para a outra corte e vira pajem ou escudeiro; aliança com o mestre |
| T-24E | Escudeiro faz 16 anos com mestre vivo | AGOT oferece a sagração; depois vem a vigília; amizade ou rancor conforme o laço |
| T-24F | Observar 10 anos em 8300 | Ordem com cerca de 36 no começo; Guarda Real sem troca de titular |
| T-23A | Teste curto do Círculo: 8300, `play` num chefe selvagem, abrir a aba de sociedades, pedir entrada, `event circle.3` se demorar | A sociedade aparece com símbolo de árvore; a noite na neve chega em 5 dias; dá para entrar |
| T-23B | `event circle.30`, `circle.31` e `circle.35` | Os bichos certos para a região; o traço aparece com ícone; a dica diz que a Fera cresce |
| T-23C | `event circle.80` num governante com herdeiro e com o traço `ae_greenseer`, aceitar os dois avisos | O herdeiro assume, o jogador continua com ele, a linhagem Green Blood existe e o antigo senhor tem "One with the Tree" |
| T-23D | `event circle.150`, depois `circle.151` e `circle.152` | A guia fala, pede as árvores, e pode ir embora |
| T-23E | Observar 10 anos em 8300 | Perto de 15 membros no começo; Bran e Jojen fora; ninguém vira árvore em massa |
| T-22A | Observar 10 anos em 8300 e medir com `ferramentas/mede_ia.py` | Guardas domésticas bem abaixo de 282, vilas e mercados acima de 4, sem mais dívidas que antes (7% dos condes) |
| T-22B | Jogador: abrir a lista de obras de um castelo e de uma cidade sem nenhuma obra | Quartel, estábulo, estaleiro e reforço continuam liberados |
| T-22C | Olhar o conselho de cinco duques da IA depois de 2 anos | Menos cargos vagos, sem troca repetida da mesma pessoa |
| T-20A | Partes L, M e N de `auditoria/TESTE-CADEIAS.md` | O que está em "Certo se" |
| T-20B | Observar 8300 até o fim do Grande Conselho, com a regra dos Outros ligada | Conselho uma vez só; um final; o jogo continua |
| T-20C | Repetir com a regra dos Outros desligada | Nenhuma janela da Longa Noite |
| T-20D | Observar uma data antiga, como 7898, por um ano | Nenhuma janela dos três arcos |
| T-13A | Single player: pedir empréstimo a um vassalo; olhar o prestígio | Desce uma vez só, quando o dinheiro chega |
| T-13B | Volantis: tomar os bens de um preso com menos de 10 e de outro com mais de 100 de ouro | Ganha 0 e 100 |
| T-13C | Tirar um Guardião do cargo, esperar 2 dias, passar por uma guerra civil | O demitido não volta |
| T-13D | Observar 10 anos em 8299 | Casamentos dos filhos da IA sem trocas repetidas |
| T-13E | `play` no Alto Septão, `event queens_trial.10`, terceira opção; repetir | Ora escapa, ora morre; se escapa, o texto seguinte fala do rio |
