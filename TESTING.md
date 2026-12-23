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
| T11 | Partida em rede do zero até o dia 5, sem salvar, em duas datas | Sem desync. Se houver, copiar logs e OOS de cada pessoa antes de reabrir o jogo |
