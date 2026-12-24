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
| T11 | Partida em rede do zero até o dia 5, sem salvar, em duas datas | Sem desync. Se houver, copiar logs e OOS de cada pessoa antes de reabrir o jogo |
