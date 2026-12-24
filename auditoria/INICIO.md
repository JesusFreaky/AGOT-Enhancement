# Início do jogo: janelas, eventos e history

23/12/2026, ramo `develop`. **Fato** é o que está no código ou no registro do jogo. **Hipótese** está marcada. A migração da seção 4 é só proposta.

Listas: `primeiro_dia.csv` (cadeia de eventos até o dia 10), `janelas_dia1.csv` (janelas dessa cadeia), `janelas_history.csv` (janelas chamadas pelo history, por data).

## 1. As janelas do começo

**Mudou na teste-8 (decisão do Arthur, 23/12/2026):** as introduções dos cenários saíram do jogo, e o contexto passou para a descrição do cenário no menu (`BOOKMARKS.md`). O que está abaixo descreve o estado anterior.

- **Saíram (17, só texto):** `century_of_blood.2`; `conquest_of_dorne.10` a `.13`; `blackfyre_rebellion.1`; `ninepenny_kings.1`; `roberts_rebellion.3`, `.4`, `.13` a `.19` e `.21`.
- **Correm escondidas, com os mesmos efeitos (19):** `roberts_rebellion.5` a `.12`; `blackfyre_rebellion.2`; `rogue_prince.1`; `ninepenny_kings.2`; `dance_of_dragons.1` e `.2`; `clash_of_kings.50`, `.502`, `.503`, `.504`, `.506` e `.507`. Além delas, 8300 usa `feast_for_crows.500` no lugar da janela `.50`, que continua para quando Daenerys conquista Meereen durante a partida.
- **Ficaram:** as que têm escolha (Aurion, desembarque de Aegon, Dança, Renly e outras), a carta de Stannis, as rixas de sangue e "The King in the North!".
- Conferência: `ferramentas/introducoes.py confere teste-7`.

- A cadeia de `on_startup` alcança 754 eventos até o dia 10: 91 no dia 0, 67 no dia 1, 188 nos dias 2 e 3, 408 do 4 ao 10. É o que *pode* rodar: a maioria depende de condição. 279 têm janela.
- As janelas de introdução não vêm de `on_startup`. São chamadas de dentro do history do personagem, e só ele as recebe. A exceção é `century_of_blood.2`, enviada a cada governante humano que não seja Aurion.
- **Só texto:** `century_of_blood.2`, Conquista de Dorne (4), Rebelião de Robert (`.3` a `.12`), fim da guerra (`.13` a `.19`), casa Glover (`.21`).
- **Com efeito na escolha:** Aurion (`century_of_blood.1`), Aegon (`aegons_landing.1`), Daemon Targaryen e Viserys (`rogue_prince.1` e `.2`), Dança (`dance_of_dragons.17`), Clash of Kings (`clash_of_kings.50`, `.500` a `.508`, `.20`), Feast for Crows (`feast_for_crows.1`, `.21`, `.31`, `.50`) e Torre da Alegria, entre outras.
- Não achei duas janelas do mesmo personagem que se anulem. Conferi as chamadas e as condições, não todas as combinações.
- **Janelas em multiplayer (hipótese):** a janela em si não deve causar desync. O risco maior é o que roda escondido no dia 0, com sorteios (ver `DESYNC.md`).

### Relógio do computador

**Fato:** `critical.0`, no dia 1, lê a data real do computador (`real_day_of_year`) e, em 11 dias do ano, abre uma homenagem no dia 6. Algumas dão prestígio, artefato, amizades ou um banquete. **Hipótese:** em rede, se os computadores estiverem em dias diferentes (fuso, meia-noite), um cria o evento e o outro não, e isso é desync. Não explica o desync comum de vocês, porque só vale nesses 11 dias. **Desligado em multiplayer** (`multiplayer = no` em `critical.0`, o mesmo teste que o jogo base usa); em single player nada muda. O mod não lê a data real em mais nenhum lugar.

## 2. Dragões

- **Fato:** o vínculo já está no history, como amizade (`add_friend`). Nenhum evento da cadeia até o dia 10 cria o vínculo dos dragões históricos. No dia 1, `dragon.0` prepara o dragão e entrega o chicote ao amigo dele.
- **Fato:** o próprio AGOT conta com a demora. `dragon.82`, que dá um dragão a quem é montador e não tem nenhum, espera 7 dias com o comentário "allow time for the 'friend' connection to be made". Bate com a demora de até uma semana vista em jogo em 7898.
- **Fato (save de 7900, versão sem a correção):** em 7898.1.2, `dragon.0` entregou o chicote a Aenar, Elaena, Aegon, Daenys, Gaemon, Jaenarys e Rhogar, e esse passo só escolhe amigos do dragão. O vínculo do history já valia no primeiro dia que passa.
- **Hipótese:** com o jogo pausado no dia 0, o CK2 ainda não mostra as amizades, venham do history ou de evento. O funcionamento interno não dá para ler.
- **Fato:** 9 vínculos têm data em que o dono ainda não tinha nascido: Vhagar (Visenya), Vermithor, Silverwing, Terrax, Nessarion, Urrax, Vassarion, Rovax e Neltharion. Balerion e Morghon têm datas corretas; se também demoram, a data não é a causa.
- **Fato:** os cinco dragões Targaryen de 7898 nasceram antes de Pedra do Dragão ter dono (7886), e o bloco do nascimento é o que os leva para a corte. **Hipótese:** isso pode atrasar a ida para a corte.
- **Montador sem traço não é erro.** Daemon ganha `dragon_rider` no dia em que faz 15 anos e Laenor, aos 18. Os outros são crianças. Têm o dragão, mas ainda não montam; a decisão de domar abre aos 14.

- **Fato (teste em jogo de 23/12, versão teste-1):** no dia 1 de 7898, Aenar não tem amigo nenhum. O vínculo do history não vale no começo.

**Aplicado, sem teste em jogo:** `roberts_rebellion.1` repete no dia 0, antes de tudo, os vínculos que o history define até a data inicial (`common/scripted_effects/AGOTE_dragons.txt`, 51 vínculos, ordem fixa, sem sorteio). Só vale com os dois vivos e ainda sem o vínculo. Fica de fora com dragões desligados ou no começo alternativo.

- O arquivo é gerado do history por `ferramentas/vinculos_dragoes.py`. Mudou um `add_friend` de dragão, rodar de novo.
- A espera de 7 dias de `dragon.82` continua inofensiva: ele só vale para montador sem dragão.
- **Corrigido em 23/12:** aqui dizia que a repetição fazia o chicote chegar ao dono no dia 1. Ele já chegava sem ela.
- **A repetição não trouxe ganho comprovado:** não aparece com o jogo pausado, e no dia 1 o vínculo já existia. Fica como está por ora; pode sair sem perda conhecida.
- **Hipótese:** quando o vínculo do history chegar, nada se duplica. O próprio AGOT usa `add_friend` em quem já é amigo, em `dragon.13`.
- **Fato (save de 7900 e 7905):** os vínculos do history chegam certos, uma vez por par. A demora só existe no começo.
- A janela "The King in the North!" (`royal_proclamations.1`) é só texto. `roberts_rebellion.1` a marca para o dia 2, por isso aparece junto; não cria o vínculo.

## 3. O registro do teste (teste-1, 7898)

1.827 linhas. Nenhum erro de sintaxe novo e nenhum evento novo sem gatilho.

**Nossos, por causa dos cortes:**

| Erro | Linhas | Situação |
|---|---|---|
| Doenças citando regiões que saíram | 12 | Corrigido |
| Religiões sem locais sagrados (Yi Ti, Leão da Noite, N'Ghai e outras) | 17 | Inofensivo: ninguém as segue. Sairiam tirando as religiões |
| Províncias ermas sem arquivo de history | 228, até 139 nossas | Inofensivo |
| `world_bone_mountains` com dois ducados sem província | 2 | Inofensivo; a região é citada em 40 lugares |

**Do AGOT:**

| Erro | Linhas |
|---|---|
| Evento sem imagem ou sem descrição | 511 |
| Personagem mandado para a corte de quem não tem corte | 332 |
| Província repetida em regiões | 157 |
| Construção sem a anterior exigida, ou que não cabe no lugar | 158 |
| Título sem nome (palácios) | 79 |
| Traço, gatilho ou efeito que não existe | 184 |
| Província sem pontos no mapa | 51 |
| Evento sem gatilho nem tempo médio | 44 |
| `prompt_name` e `show_portrait` com campo que o jogo não aceita | 10 |

## 4. O que pode ir para o history

O history aceita `effect = { }`: 291 usos no jogo base e 2.984 no history de personagens do AGOT. Aceita regra de jogo e DLC como condição, e o jogo base já cria linhagens ali. Vale para qualquer data inicial, desde que cada bloco tenha a data certa.

| Hoje no evento do dia 0 (`roberts_rebellion.1`) | Destino | Motivo |
|---|---|---|
| Marcas de guerra civil dos títulos (60 variáveis) | History dos títulos | Fixo; há 18 usos iguais |
| Marcas de casa e de personagem, traços de retrato de coroa | History do personagem | Fixo por data |
| Linhagens históricas (14) | History do fundador | O jogo base faz assim |
| Bosques sagrados (52 construções) | History das províncias | Fixo, sem regra de jogo |
| Estradas (59) e escravidão (60) | Ficam em evento | Dependem de regra e de quem é o dono |
| Culturas extintas (32), estações | Ficam em evento, sem sorteio | Cultura não tem history |
| Títulos e locais sagrados de antes da Perdição | Ficam | Só valem antes de 7898 |
| Meistres, septões, famílias, dono dos rebeldes | Ficam | Sorteados entre os vivos |
| Mundo aleatório e começo alternativo | Ficam | Não usam o history |

### Ordem proposta

| # | Passo | Ganho | Risco |
|---|---|---|---|
| 1 | Dragões: vínculo repetido no dia 0 (aplicado, falta testar) | Vínculo desde o começo | Baixo |
| 2 | Acertar as 9 datas de vínculo | History coerente | Baixo |
| 3 | Marcas de guerra civil dos títulos (aplicado, falta testar) | 58 das 59 marcas a menos no dia 0 | Baixo |
| 4 | Marcas e traços fixos (aplicado só nos 9 traços de coroa dos fundadores, falta testar) | 9 efeitos a menos no dia 0 | Baixo a médio: conferir as 22 datas |
| 5 | Bosques sagrados (aplicado, falta testar) | 49 das 52 construções a menos | Médio: começo alternativo |
| 6 | Linhagens históricas | Menos buscas sorteadas | Médio a alto: membros mortos e datas |

**Passo 3, aplicado:** `ferramentas/marcas_guerra_civil.py`. 58 marcas em 49 títulos foram para o history, em 900.1.1. O estado é igual ao de antes em 716 datas de 7898 a 8305, entre elas as 22 dos cenários.

- **Fato:** nos saves, os 51 efeitos do history de títulos com data anterior a 7898 (marcas e variáveis) valeram todos, inclusive em 9 títulos sem dono.
- O evento ainda põe as marcas no mundo aleatório e com a regra de reinos despedaçados. `e_mexikha` ficou no evento, porque é um título inativo no history.
- Eventos e efeitos que leem essas marcas antes desse ponto do dia 0: nenhum que mude o resultado.

**Passo 4, o que apareceu:** as marcas de nome tradicional das casas não podem ir para o fundador delas. O evento as põe em casas cujo personagem ainda não nasceu (Baratheon e Targaryen, pelo fundador Blackfyre), e o history só valeria depois do nascimento.

**Passos 4 e 5, aplicados:** `ferramentas/dia0_history.py`. Estado igual ao de antes em 759 datas de 7898 a 8305, entre elas as 22 dos cenários.

- **Bosques:** 49 construções em 17 templos vão para o history das províncias. Porto Real entra em 8000, quando o templo é erguido. O septo de Ponta Tempestade fica no evento: a condição dele olha ano e mês separados e não cabe em data fixa.
- **Fato:** no save de 7900, mais de 99% das construções do history de províncias com data anterior estão lá, inclusive as que têm `trigger = { always = no }`, como os bosques.
- **Mundo aleatório:** pode herdar as construções das províncias. Antes não tinha esses bosques, então o evento agora os retira só nesse modo.
- **Coroas:** só o traço dos 9 fundadores, todos mortos antes de 7898. **Fato:** nos saves, os 492 mortos antes de 7898 com traço datado no history têm todos eles. A varredura dos outros reis mortos da casa continua no evento.
- **Fica no evento:** nomes tradicionais das casas, donos originais dos artefatos, `no_traditional_claims` e o que olha quem está vivo ou casado.
- **Candidato novo:** `prohibited_nickname_location`, uma varredura de todas as províncias para marcar uma lista fixa. Falta provar que o history aceita marca de província.

**Primeiro teste em jogo da teste-3 (Século de Sangue, só o primeiro dia) e onde a investigação parou:**

- **Fato:** o funeral do Brandon não abre mais.
- **Fato:** com o jogo pausado no dia 0, Aenar está sem amigos nem dragões, e a tela de Winterwood oferece o nível IV do bosque, ou seja, ele não consta como construído. Foi relatado que se acerta sozinho ao andar o tempo; falta confirmar por save o dia e se vale para os dois.
- **Fato:** nos saves de 7900, 7905 e 7910, de versões anteriores à mudança, Winterwood tem 2 dos 4 níveis. Os outros templos têm todos. **Causa:** ver abaixo.
- A prova por script compara os arquivos, não o que o jogo mostra na tela.

**Bosque de Winterwood, causa da perda:**

- **Fato:** a extorsão de súditos (`decisions/ze_war_chest.txt`, evento `ZE.21000`, opção de tomar bens da Igreja) destrói 2 construções sorteadas de um templo com 4 ou mais. Winterwood começa com exatamente 4; os outros têm até 3, menos Harrenhal, com 5.
- **Fato:** no save de 7900, Winterwood tem o modificador `seize_church_assets`, que dura 5 anos e termina em 7904.10.28. A extorsão foi em 7899.10.28. Na outra partida só há os mesmos 2 níveis que sobram, sem o modificador, que já teria vencido.
- O código é igual ao do AGOT original. Não é limite de construção, ordem nem data, e não tem ligação com a ida para o history.
- **Hipótese:** o nível IV por construir na tela do dia 0 é só exibição antes do primeiro dia. O modificador ainda não existe nessa hora.
- **Escolha de jogabilidade:** as árvores-coração podem ser poupadas da extorsão. Sem aprovação, nada muda.
- **Quem pode ser atingido:** desde o começo, Winterwood (4 construções), Harrenhal (5) e o Grande Septo de Baelor (5, com o mosteiro, a partir de 8000). Os outros 15 templos têm de 1 a 3 e entram na mira quando chegam a 4 construções.
- **Como poupar:** o comando do jogo sorteia qualquer construção e não aceita exceção. O caminho é guardar os níveis do bosque antes, destruir e repor, como `symmetrical_start_effect` já faz. Templo que só tem bosque deixaria de ser alvo, senão seria ouro sem custo.
- Cerco, saque e falência também destroem construções sorteadas e ficariam como estão.

## 5. Linhagens históricas: ficam no evento

O jogo base cria linhagens no history (62 vezes), mas só com o comando de criar. Ele nunca põe membros à mão ali. O AGOT precisa pôr, e por isso não dá para provar resultado igual:

- **Quem entra:** o evento inclui toda a dinastia não bastarda, viva ou morta, e tira ou soma casas inteiras. No save de 7900, 4 dos 12 Lannister e 1 dos 12 Stark não descendem do fundador: só pelo sangue, ficariam fora.
- **Quem não devia entrar:** Durrandon tem 8 descendentes de outra dinastia, Gardener 10, Reyne 5 e Stark 4. Criada no history, a linhagem poderia passar a eles.
- **Depende da partida:** Targaryen muda de fundador conforme quem tem Pedra do Dragão ou o Trono de Ferro; Tully e Greyjoy só existem se o fundador for rei; as reivindicações dependem das regras de jogo.
- **Ganho pequeno:** sairiam até 14 comandos de criação. As varreduras das casas, que são o que pesa, continuariam no evento.
- **Achado:** a linhagem Mudd só é criada antes de 6670, então nunca aparece nos 22 cenários. Já era assim.

**Busca direta, aplicada (falta testar em jogo):** `ferramentas/buscas_diretas.py`. O evento achava cada casa por `random_character`, só para chegar a um membro qualquer. Em 21 das 35 buscas (20 casas), ele agora parte de um membro fixo, morto antes de 7898.

- **Prova:** qualquer membro leva ao mesmo conjunto, a casa toda. Só importa que haja alguém vivo e não bastardo, e nessas 20 casas há em todas as 1.387 datas em que alguém do history nasce ou morre, de 7898 a 8300, inclusive nas dos cenários. O corpo de cada bloco e o resto do evento são iguais aos de antes.
- **Fato:** no save de 7900, os 20 membros fixos existem com a casa certa, e nas 18 casas que estão em alguma linhagem todos os membros nascidos antes de 7898 estão nela, vivos ou mortos.
- **Segurança:** no mundo aleatório, ou se o membro fixo não existir, a busca antiga continua valendo.
- **Ficam com sorteio 14 buscas:** casas sem ninguém vivo em alguma data (Stark em 8300.3.1, Blackfyre, Baratheon, Gardener e outras), casas sem membro fixo que sirva (Targaryen, Bolling, Oldflowers) e Arryn de Gulltown, que o script não avaliou.

## 6. Sorteios do dia 0

No dia 0, 36 dos 91 eventos da cadeia têm sorteio; no dia 1, 30 de 67. **Hipótese:** um sorteio só causa desync se as máquinas já estiverem diferentes, ou se rodarem um número diferente de sorteios. Fixar reduz os lugares onde isso pode começar, mas não prova a cura.

**Fato:** no save de 7900, cerca de 14.500 personagens fora do history nasceram antes de 7898. Pelo menos 2.009 são filhos de alguém do history e 983 são cônjuges. É uma conta aproximada, porque o jogo também cria cortesãos por conta própria.

| Evento | O que gera | Fixar ou adiar | O que o jogador perderia |
|---|---|---|---|
| `roberts_rebellion.150` | Um cônjuge para governante solteiro da IA que é o único vivo da casa, e para quem tem filhos sem mãe ou pai registrados; o cônjuge criado vira essa mãe ou pai. Sorteia traços, combate e 2% ou mais de já ter morrido | Fixar só no history, com milhares de pessoas em 22 datas. Mais simples: sortear menos coisas por cônjuge | Fixo: mesmos cônjuges em toda partida. Adiado: governante solteiro nos primeiros dias, com risco de a IA casá-lo antes |
| `roberts_rebellion.151` | Até 6 filhos, mais irmãos, por governante com família pequena. A idade é sorteada e corrigida em laços | Trocar os laços por uma idade calculada uma vez, com a mesma média | Idades um pouco diferentes. Adiado: herdeiros faltando no dia 1 |
| `roberts_rebellion.1`: estação | Só quando a data não tem estação definida | Pode ser fixa por data, já que as outras são | Todo começo na mesma data teria a mesma estação |
| `roberts_rebellion.1`: Cidadela | Três arquimeistres, especialidades e elos, em laços | Pode ir para o history ou ficar fixo | Variedade de mestres que quase ninguém olha |
| `roberts_rebellion.1`: meistre do jogador | Um meistre para cada jogador humano que não tem | Adiar 1 dia é possível | Um dia sem meistre |
| `roberts_rebellion.1`: donzelas de Pentos | Duas cortesãs | Pode ir para o history | Nada relevante |
| `roberts_rebellion.1`: educação em Westeros | Troca a educação de erudição por outra, sorteada, em todos os personagens | Escolha fixa pelo maior atributo | A variedade; mudaria muitos personagens |
| `roberts_rebellion.1`: artefatos (22) | Nada quando só há um exemplar: a busca sorteada acha o único dono | **Aplicado em 7**, que só podem ter um exemplar no começo. Os outros 15 ficam: cada rei do history acrescenta uma coroa, ou o mundo aleatório pode criar outra (no save de 7900 há 2 Coroas do Inverno) | Nada |
| `roberts_rebellion.1`: Irmã Negra | Local ao norte da Muralha, só com o Corvo de Sangue morto | Deixar | Fixo, todos saberiam onde está |
| `wildfire.40` | Mestres das guildas de alquimistas | Adiar 2 dias é possível | Guildas vazias por 2 dias |
| `slavery.4004` | Escravos na corte de governantes | Adiar é possível: parte das chamadas já espera de 1 a 3 dias | Escravos chegam depois |
| `dynastic_rivalry.200` a `.204` | Rivais entre casas inimigas (Blackwood e Bracken, por exemplo); parte só em certas datas | Rivais fixos no history | Mesmos rivais em toda partida |
| `combat_trait.9` | Traços de combate e cavaleiros entre vassalos | Adiar é possível | Traços chegam depois |
| `HF.1`, `valyria.997` e `.999` | Conquistadores e dragões de Valíria | Deixar: só em mundo despedaçado ou com Valíria restaurada | - |

**Quantos ainda sorteiam:** os 36 continuam com algum sorteio; `roberts_rebellion.1` só tem menos. Seis não rodam numa campanha nova comum: `HF.1`, `HF.5`, `REP.908` (só em jogo salvo) e `valyria.997` a `.999`. Restam até 30, conforme a data.

**Ordem sugerida, se aprovada:** 1) artefatos e linhagens por busca direta (aplicado onde houve prova); 2) donzelas de Pentos e Cidadela; 3) guildas e escravos adiados; 4) laços de `.151`. O `.150` por último, e só com os arquivos de um desync em mãos.

Nenhum passo mexe nos sorteios das famílias, que continuam os principais suspeitos do desync.

## 7. Sequência do começo: atual e alvo

Contagem do que *pode* rodar por dia (cadeia de `on_startup`, com condições não avaliadas): dia 0, 91 eventos, 36 com sorteio; dia 1, 67 e 30; dia 2, 154 e 32; dia 3, 34 e 9; dia 4, 19 e 6; dia 5, 18 e 4; dia 6, 168 e 64; dia 7, 101 e 30; dia 8, 72 e 23; dia 9, 21 e 6; dia 10, 9 e 2.

**Como estava (teste-4)**

| Dia | O que roda |
|---|---|
| 0 | `roberts_rebellion.1`: tudo, em ordem de escrita. Mundo, meistre e sacerdote dos jogadores, alquimistas, famílias, artefatos, linhagens. Em multiplayer, parte ia para `.160`, com o código repetido |
| 1 | `.160` (só multiplayer), `.2` (o que o criador de governantes precisa, triarcas), medo, casas cadetes, cargos da IA, fé sincrética, vassalos livres de `45341` |
| 2 e 3 | Proclamações, casamentos nômades, estradas, recrutas, `royal_proclamations.*` |
| 4 a 10 | Bancos, Guarda Real, reivindicações, dragões sem dono (dia 7), homenagens (dia 6, só single player) |

**Alvo**

| Fase | Dia | Regra | Onde |
|---|---|---|---|
| 1. Mundo | 0 | Igual para todos, ordem fixa. Em multiplayer, sem olhar quem é jogador | `.1` |
| 2. Pessoas que ninguém consulta no dia 0 | 1 | Alquimistas saem do dia 0 | `.160` |
| 3. O que depende de jogador ou IA | 1 | Cargos da IA, fé sincrética, proclamações, nômades, medo, casas cadetes; meistre e sacerdote do jogador (dia 0 em single player) | `.160` e `.161` |
| 4. Criador de governantes | 1 | Como no AGOT | `.2` |
| 5. Janelas e avisos | 2 em diante | Só o jogador vê; efeito só pela escolha dele, que o jogo transmite aos outros | sem mudança |

**Aplicado, sem teste em jogo** (`ferramentas/dia0_fases.py`)

- **Caminho único:** cargos da IA, fé sincrética, proclamações, nômades, medo e casas cadetes rodam em `.160`, no dia 1, nos dois modos. Meistre e sacerdote têm um código só, `.161`. O arquivo do evento perdeu a cópia que a teste-4 criou.
- **Só em multiplayer:** meistre e sacerdote no dia 1 (em single player seria pior começar a pausa inicial sem eles), dia dos traços de combate, esposa de quem está só, chance de parar de criar parentes, regra das famílias. O texto das famílias é idêntico ao da teste-4, então a regra e o mundo aleatório ou despedaçado continuam iguais.
- **Visível em single player:** proclamações chegam um dia depois (dia 3 em vez de 2); alquimistas chegam no dia 1; o aviso de parente que virou meistre, com 15 de prestígio, não sai mais no dia 0. Fora do dia 0, sai como antes.
- **Buscas:** dez varreduras de todos os personagens viraram três: títulos de cavaleiros e clero (4 em 1), crianças e prazos de tirania e desonra (4 em 1), desfigurados e corte de quem não tem terra (2 em 1). O script confere que cada bloco manteve condição e efeito e que o filtro novo não deixa ninguém de fora. São 7 varreduras a menos; com os 14.148 vivos do save de 7900, cerca de 99 mil testes a menos, uma vez só, no dia 0. Quanto isso dá em tempo, só medindo em jogo.
- `.1` e `.160` somados: varreduras de governantes escritas no código, de 32 para 26, já com `.161`.
- **Ficou de fora:** `valyria.998` escolhe condado que não seja de jogador. Só roda antes de 7886, fora dos 22 cenários, e o resto de `valyria.999` depende dele na hora. Adiar poderia quebrar as colônias sem ganho.
- **Ficou de fora:** adiar os escravos (`slavery.4004`). Parte já espera de 1 a 3 dias, e o resto alimenta mercadores no começo.
- **Ficou de fora:** as janelas dos dias 2 a 10. Muitas escolhas dão ouro, prestígio ou guerra, mas quem escolhe é o jogador e o jogo transmite a escolha.

## 8. O que cabe no history (24/12/2026)

Leitura do código, sem teste em jogo. Lista em `classes_inicio.csv`, feita por `ferramentas/classes_inicio.py`.

A cadeia que sai de `on_startup` pode alcançar 755 eventos até o dia 10. Só 79 são configuração; os outros 676 são consequência ou jogo normal.

| Classe | Eventos |
|---|---|
| Fixo, cabe no history | 1 (`unoccupied.1`, as ruínas) |
| Sorteado, pode virar fixo | 24 |
| Não cabe no history | 41 |
| Não roda em campanha nova comum | 13 |

**Correção:** a primeira contagem dava 11 fixos. Lendo os eventos inteiros, dez não são:
- `wildling.1`, `pirate.1` e `pirate.199` valem também para governantes que o jogo gera na hora, que não têm history.
- `HF.20372` (coroação) e `HFP.24025` (anciões) sorteiam.
- `dragon.0` depende da amizade com o dragão, que não vale no dia 0. `nightswatch.21` só roda sem comandante, com escolhido sorteado. `dothraki.900` depende da regra de escravidão e de cortesãs geradas.
- `maintenance.41` e `.53` rodam também ao carregar um jogo salvo.

**Ruínas, aplicado (`ferramentas/ruinas_history.py`), sem teste em jogo**
- 73 dos 123 comandos que criavam donos de ruína saem do evento. Em 8299, de 90 criações no dia 0 sobram 17.
- Entram 70 personagens fixos (123461 a 123530) em `unoccupied.txt`, no modelo que o AGOT já usava em 123456 a 123460. Os três a menos eram donos que perdiam o condado e morriam no dia seguinte (`c_ghozai`, `c_sar_mell`, `c_tyvis`).
- **Gabarito:** no save de 8299.3.4, os 90 donos criados batem um a um com o código, na ordem.
- **Conferência:** 842 datas de 7898 a 8305, entre elas as 22 dos cenários e cada virada: mesmos títulos em ruína, mesmas marcas, construções e vassalagem. Zero diferença. Compara os arquivos, não o jogo.
- **Muda um pouco:** os donos podem ganhar traços de personalidade sorteados pelo jogo, como os cinco do AGOT já ganham, e aparecem muito velhos. São imortais e incapazes, então isso não deve ter efeito.
- **Continua sorteado:** os cortesãos de cada condado em ruína (`unoccupied.101`).
- **Ficam no evento:** península valiriana (cinco condados, não mexer), `c_qal` (tem governantes no history), `b_essaria1` e `b_ghardaq2` (o history delas mudaria o governo do dono), e os blocos de antes de 7886.

**Tirado:** `roberts_rebellion.20`, uma janela escondida sem nenhum efeito. Os outros 13 da última classe servem a jogo salvo, mundo despedaçado, começo aleatório ou single player, e ficam.

**Escolha do Arthur:** os 24 sorteados, como rivais, escravos, alquimistas e famílias. As famílias (`.150` e `.151`) por último: só as mães seriam 9.728 pessoas a mais, e parentes de uma época apareceriam nas seguintes, mudando herdeiros.
