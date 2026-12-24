# Mapa das causas possíveis do desync

24/12/2026, ramo `develop`. Feito só por leitura do mod e dos dois saves da teste-13 (`saves\2026-12-23 teste-13 MP desync`). Nada foi testado em jogo nem em rede. Este arquivo corrige três pontos de `DESYNC.md`; onde os dois discordam, vale este.

## Resumo

- **O sorteio estava igual nos dois PCs quando o dia 4/3 começou.** Ele se separa no meio do dia 4/3. `DESYNC.md` dizia que já começava diferente.
- **O que os saves apontam como causa mais provável: as regras do jogo não chegaram ao convidado.** O anfitrião jogou com 11 regras fora do padrão, vindas do `settings.txt` dele; o convidado, com tudo no padrão. A primeira rolagem do dia que lê uma regra já sai diferente.
- **O nome diferente do título ("Essaria" contra "Rhaesh Khadokh") não tem a ver com regra.** É resto de memória: os dois PCs chegaram a 3/3/8299 por caminhos diferentes no lobby.
- **O 399º personagem não é o ponto de separação.** É só um dos primeiros em que a diferença fica visível.
- Nada do que nós acrescentamos ao AGOT 2.2 aparece como causa. As duas causas prováveis são do jogo base e do AGOT original.

## Fatos novos tirados dos dois saves

1. **Ambições escolhidas em 4/3: as 70 são iguais nos dois PCs, com a mesma semente.** 67 delas têm data de 4/3.
2. **Casamentos de 4/3:** 5 dos eventos de casamento agendados nesse dia (`500995`, 4 dias) têm a mesma semente nos dois PCs; 3 já não têm.
3. **Focos escolhidos em 4/3:** dos 67, 16 têm a mesma semente e o mesmo dono, 13 têm a mesma semente em **outro personagem**, 38 têm semente que só existe num dos PCs. Exemplo: a semente 440509507 foi para o personagem 18282 no anfitrião e para o 137300902 no convidado.
4. Leitura dos itens 1 a 3: os dois PCs tiram a mesma fila de números, mas um deles gasta números a mais (ou a menos) no caminho. A fila vai saindo de passo aos poucos, até não coincidir mais.
5. **Doença (`6063`), o indício que `DESYNC.md` descartou, volta a valer.** A rolagem de saúde não é diária: nos três saves de solo (regra `fewer`) os agendamentos vêm em lotes de cerca de 5. No dia 4/3 o anfitrião agendou 2 e o convidado 10. Com `fewer` espera-se 5; com o padrão, 10. A conta de `DESYNC.md` ("8 a 13 em 14 dias") somava lotes, não dias.
6. **O formato do bloco de regras muda conforme a partida.** Save de solo: todas as regras do `settings.txt`, até as que o AGOT não tem. Save do anfitrião em rede: só as 11 fora do padrão. Save do convidado: nenhuma.
7. **Os nomes culturais estão ligados no anfitrião.** `c_essaria` aparece como "Vaes Khadokh" nos dois saves, e assim dezenas de outros títulos. A regra `cultural_title_names = off` do `settings.txt` dele não está valendo, porque o AGOT não tem essa regra.
8. **Só quatro nomes diferem, todos de hordas dothraki** (títulos criados pelo jogo para os khals, sobre `k_essaria`, `k_painted_mountains`, `k_sarnath` e `k_sathar`). No anfitrião ficou o nome comum; no convidado, o dothraki.
9. **Um brasão difere:** `b_windwyrm`. No anfitrião foi gerado para um dono de religião `valyrian_rel`; os donos dessa religião são os de 7900 a 8021. No convidado foi gerado para `rhllor`, a religião do dono em 8299.
10. **Três personagens têm número trocado entre os PCs** (999011181 a 999011183) e, a partir de 999011177, os criados em 4/3 não são os mesmos. O anfitrião criou primeiro uma esposa para o barão 1879; o convidado não criou. É consequência do sorteio fora de passo, não causa.
11. O save não guarda a dificuldade. O `settings.txt` do anfitrião está em `VERY_HARD`.

## Causas, da mais provável à menos

### 1. Regras do jogo diferentes em cada PC — alta

- **Onde:** `Documents\Paradox Interactive\Crusader Kings II\settings.txt` do anfitrião, bloco `game_rules`. No mod, quem lê: `events/health_events.txt:868-950` (`6063`, chamado em `common/on_actions/00_on_actions.txt:688`), mais 16 leituras de `silly_events`, 8 de `culture_conversion`, 5 de `adventurers`, 4 de `provincial_revolts`, 2 de `multiplayer_assassinations`, 2 de `aztec_invasion`. As regras `dejure_drift`, `dejure_drift_duration`, `vassal_republics` e `vassal_theocracies` são lidas pelo próprio jogo.
- **Mecanismo:** na rolagem de saúde, `6063` pesa metade com `non_epidemic_diseases = fewer`. O mesmo número sorteado dá "doença" num PC e "nada" no outro. Quem recebe a doença agenda um evento, o que gasta mais um número da fila. Daí em diante a fila está fora de passo.
- **Por que difere entre máquinas:** cada PC parte das regras do seu `settings.txt`. O save do convidado mostra todas no padrão (fato 6).
- **Motivos da nota alta:** fatos 4, 5 e 6 apontam para o mesmo lado; explica por que carregar um save resolve (o save leva as regras do anfitrião para todos); a rolagem de saúde acontece no dia 4/3 para a fatia certa de personagens.
- **O que não sei:** por que as regras não chegaram. Arthur explicou o caminho (24/12): abre a rede, abre o anfitrião, escolhe o cenário, **monta as regras**, clica em Host; depois disso as regras ficam travadas e o convidado entra. Ou seja, o convidado nunca está no lobby quando as regras são montadas. Isso combina com a hipótese (a): o jogo manda cada mudança de regra para quem está no lobby na hora, e não manda a lista inteira para quem entra depois. Hipótese (b), sem prova: os dois valores que o AGOT não conhece (`aztec_invasion = random`, `culture_conversion = faster_melting_pots`) quebram o envio. Hipótese (c): as regras chegam e o save do convidado é que não as grava; ver "O que separa as hipóteses", no fim.
- **Como testar sozinho:** não dá para provar sozinho.
- **Como testar em rede (10 minutos):** ~~mexer nas regras com o convidado no lobby~~ não existe: depois de aberto o Host as regras não mudam (correção do Arthur). O teste possível: pôr **todas as regras no padrão antes de abrir o Host**, jogar de 3/3/8299 até o dia 10 sem salvar. Sem desync: era regra. Se o convidado consegue abrir a tela de regras no lobby, mesmo só para ler, vale ele dizer o que vê numa partida com as 11 regras: isso separa (a) de (c) sem jogar.
- **Conserto proposto:** ver "Conserto pelo lado do mod", no fim. O anfitrião não tem como corrigir no lobby.

### 2. Dificuldade diferente em cada PC — média

- **Onde:** `settings.txt` (`difficulty="VERY_HARD"` no anfitrião). No mod: `events/bankruptcy_events.txt:160, 165, 482, 486` (`bankruptcy.1`). No jogo base: os modificadores de dificuldade da IA e do jogador.
- **Mecanismo:** `bankruptcy.1` dá à IA 50% ou 100% de ouro a mais no empréstimo conforme a dificuldade. Ouro diferente muda as decisões da IA.
- **Por que difere:** a dificuldade vem do `settings.txt` e não vai no save (fato 11). Não sei se o lobby a envia.
- **Motivo da nota:** herdado do AGOT 2.2, igual nas quatro linhas. Se o lobby não envia, basta um PC em dificuldade diferente. Mas carregar o save não corrigiria isso, e vocês dizem que corrige.
- **Como testar em rede:** os dois conferem a dificuldade no lobby antes de começar. É de graça e vale fazer junto com o teste 1.
- **Conserto proposto:** nenhum no mod, por enquanto. Se for a causa, trocar o teste de dificuldade por uma regra do jogo, que vai no save.

### 3. Restos de outra data na memória do anfitrião ou do convidado — média

- **Onde:** no jogo, não no mod. Prova: fatos 8 e 9.
- **Mecanismo:** no lobby, cada troca de data refaz o histórico por cima do que já estava na memória. Brasões e nomes gerados para a data anterior ficam. O brasão de `b_windwyrm` do anfitrião foi feito para um dono que só existe entre 7900 e 8021: o PC dele passou por uma data dessas antes de chegar a 8299. O do convidado não passou, ou passou por outra.
- **Por que difere:** o lobby abre numa data, o anfitrião clica em outra, o convidado entra antes ou depois do clique. Cada PC faz um caminho.
- **Motivo da nota:** está provado que sobra resto, mas só de enfeite (nome e brasão). Não achei resto que mude jogo: personagens, dinastias, províncias e marcas do dia 0 são iguais. E o sorteio começa o dia 4/3 igual, o que pesa contra.
- **Isto responde ao nome do título:** o jogo cria a horda de cada khal e copia nela o nome que o título-base tem naquele instante. Num PC o título-base já tinha o nome dothraki, vindo de uma passada anterior do histórico; no outro, ainda não.
- **Como testar sozinho:** abrir o jogo, ir direto a 8299 sem clicar em outra data, começar e salvar no dia 0; fechar. Abrir de novo, clicar antes em 7998 e depois em 8299, começar e salvar. Comparar os dois saves: se os quatro nomes e o brasão mudam, o mecanismo está confirmado.
- **Como testar em rede:** pelo caminho que o Arthur descreveu, o convidado só entra depois da data escolhida, então não há como ele entrar antes. O que dá para fazer: o anfitrião abre o jogo, vai direto ao cenário de 8299 sem clicar em outra data antes, e o convidado entra com o jogo recém-aberto (sem ter passado por outro lobby ou partida desde que abriu o CK2).
- **Conserto proposto:** nenhum no mod. É regra de uso.

### 4. Gatilho com sorteio em janela de evento — baixa

- **Onde:** `events/birth_events.txt:4697, 4710` (texto), `events/clash_of_kings_events.txt:5377`, `events/imprisoned_events.txt:2599, 2606`, `events/tournament_events.txt:4909`, `events/wol_theology_events.txt:1114, 1126, 1167` (opções), `events/rip_treatment_events.txt:7673`.
- **Mecanismo:** `random = N` dentro de `trigger` de opção ou de texto. Se o jogo avalia isso para desenhar a janela, só o PC que vê a janela gasta o número.
- **Motivo da nota:** são 42 usos, os mesmos do AGOT 2.2, nenhum nosso. Nenhum desses eventos aparece para jogador no dia 4/3.
- **Como testar:** não vale o esforço antes das causas 1 a 3.
- **Conserto proposto:** trocar por `random_list` no `immediate`, gravando uma marca. Só se as outras causas caírem.

### 5. Eventos nossos que só existem em rede — baixa

- **Onde:** `events/roberts_rebellion_events.txt:83-87, 5333, 5746-5990` (`roberts_rebellion.160` e `.161`), `events/critical_events.txt` (1 teste de `multiplayer`).
- **Mecanismo:** em rede, o meistre e o sacerdote do jogador e as tarefas que dependem de quem é IA passam do dia 0 para o dia 1, que é o dia do desync.
- **Motivo da nota:** são agendados no dia 0 com semente guardada, e as sementes do dia 0 são iguais nos dois PCs. Robb e Stannis já têm meistre e sacerdote, então `.161` não criou ninguém: entre os criados em 4/3 não há nenhum para eles. E o sorteio segue igual depois deles (ambições).
- **Como testar sozinho:** não dá; só rodam com `multiplayer = yes`.
- **Conserto proposto:** nenhum.

### 6. Arquivos fora do checksum — baixa

- **Onde:** `interface/` (dezenas de arquivos diferentes do AGOT 2.2 ou novos, entre eles `game_rules.gui`, os `domestic_*.gui` e os atalhos da teste-13), `gfx/`, `localisation/`.
- **Mecanismo:** não entram na conta do checksum, então dois PCs com versões diferentes entram na mesma partida sem aviso.
- **Motivo da nota:** nenhum desses arquivos roda regra de jogo. `game_rules.gui` só desenha a tela das regras. Só vira problema se o convidado tiver outra versão do mod inteiro, e aí o checksum do resto acusa.
- **Como testar:** os dois comparam o checksum do menu. Já é o costume.

### 7. Quem é jogador no dia 0 — descartada para esta partida

`DESYNC.md` tratou disso. Os dois saves mostram o dia 0 igual: mesmos 27.077 personagens na mesma ordem e 2.596 sementes iguais.

## O personagem da posição 399

- É Gawen Westerling (199), senhor de `d_the_crag`. No dia 4/3 a IA dele escolheu foco, e o evento `mega_wars.21` foi agendado para ele.
- Ele não é o primeiro a divergir. Na ordem do save, o primeiro evento com semente diferente é `maester.40` do médico 160137 (posição 257), contratado nesse dia.
- A ordem do save não é a ordem em que o jogo processa. Na fatia da IA desse dia (id com resto 3 na divisão por 28), os personagens 143, 255 e 1263 têm foco com a mesma semente nos dois PCs, e 3, 31, 87 e 199 não têm. Os iguais e os diferentes estão misturados.
- O que gasta sorteio antes dele: a escolha de ambição de 67 personagens (igual nos dois PCs), a rolagem de saúde da fatia (onde a regra de doença entra), os casamentos da IA e a contratação de médicos.

## O que vem do AGOT 2.2 e o que é nosso

| Coisa | Origem |
|---|---|
| Leitura de regras em eventos (36 leituras das 11 regras) | AGOT 2.2 e jogo base |
| `bankruptcy.1` lendo a dificuldade | AGOT 2.2 |
| Gatilhos com `random` | AGOT 2.2 e jogo base, sem acréscimo nosso |
| `any_player` e `ai = no` em eventos | AGOT 2.2; nós tiramos os do dia 0 em rede |
| `roberts_rebellion.160` e `.161`, regra `initial_families` | nossos |
| Rolagens anuais em `common/on_actions/01_agot_enhancement_pulses.txt` | nossas; não leem regra nem jogador |
| `ae_guerra`, `ae_volantis` | nossos; não leem regra nem jogador |
| Arquivos de `interface/` | nossos; fora da simulação |

Conferido por script: nenhum evento do mod lê uma regra que o mod não define, nem um valor que a regra não tem. O problema dos dois valores desconhecidos está só no `settings.txt`.


## O que separa "a regra não chegou" de "chegou e o save não gravou"

Procurei nos dois saves algum efeito certo de cada uma das 11 regras do anfitrião. **Não há.** Nenhuma delas grava marca, modificador ou evento agendado de forma determinada nos primeiros dias:

| Regra do anfitrião | Padrão do mod | Quem lê | Rastro possível em 4 dias |
|---|---|---|---|
| `non_epidemic_diseases = fewer` | `default` | script, 8 usos em `health_events.txt` (peso de `6063` pela metade) | só a contagem de `6063`: 2 contra 10 |
| `silly_events = unrestricted` | `on` | script, 16 usos, todos em peso ou condição de evento raro | nenhum |
| `culture_conversion = faster_melting_pots` | `off` | script, 8 usos, eventos de tempo médio longo | nenhum |
| `adventurers = rare` | `normal` | script, 5 usos, tempo médio longo | nenhum |
| `provincial_revolts = none` | `normal` | script, 4 usos (piratas e selvagens), e o código do jogo | nenhum |
| `multiplayer_assassinations` | `free` | script, 2 usos, só quando alguém tenta matar | nenhum |
| `aztec_invasion = random` | `on` | script, 2 usos, invasão que o AGOT não usa | nenhum |
| `dejure_drift`, `dejure_drift_duration`, `vassal_republics`, `vassal_theocracies` | várias | só o código do jogo | nenhum |

O que os saves dão:

- **A favor de "não chegou":** o arquivo do convidado foi escrito pelo jogo do convidado, com o que ele tinha na memória, e traz só `alternate_start=no`. O do anfitrião, escrito pelo mesmo programa, traz as 11. Para valer a hipótese (c), o jogo teria de gravar as regras só quando é anfitrião. Não tenho como excluir isso pelos arquivos.
- **A contagem de doença não decide.** Os 2 personagens com `6063` no anfitrião (283 e 999007327) não estão entre os 10 do convidado. Com regra igual e sorteio igual, as listas seriam iguais; com regra diferente, o peso muda e a lista inteira muda. Mas se o sorteio já estava separado antes dessa passada, as listas também saem diferentes com regra igual. 2 e 10 batem com "metade" e "inteiro", e é só isso.
- **O que decide de verdade** é o teste de todas as regras no padrão, ou o convidado ler a tela de regras no lobby.

## Conserto pelo lado do mod (proposta, nada aplicado)

### O que o jogo iguala no começo

Numa partida nova em rede, cada PC monta o mundo a partir dos próprios arquivos e roda o dia 0 por conta própria. É por isso que nomes e brasões saem diferentes (causa 3) e que carregar um save resolve: no save carregado, o convidado recebe o arquivo do anfitrião inteiro, com regras, marcas e variáveis. Depois do começo, o que viaja entre os PCs são os comandos dos jogadores (cliques), não o estado.

### a) Evento do anfitrião no dia 0 gravando as regras em marcas globais — não funciona

O evento rodaria nos dois PCs, cada um lendo a própria regra, e gravaria marcas diferentes. Marca global não é enviada; cada PC calcula a sua. A única coisa que viaja é a escolha de um jogador: daria para mostrar ao anfitrião uma janela por regra, com uma opção por valor, e ler o clique. São 56 regras lidas em script, uma janela para cada, e não sei se o PC do convidado aceita uma opção cuja condição é falsa nele. Custo alto, resultado incerto, e não alcança as regras do código (item d).

### b) Trocar `has_game_rule` por outra leitura — caro demais

1.025 usos em 114 arquivos, 56 regras. Das 11 do anfitrião, 45 usos. Só uma mexe em sorteio nos primeiros dias: `non_epidemic_diseases`, em `6063`. Tirar essa leitura acabaria com a regra, e as outras dez continuariam diferentes, só que mais devagar.

### c) Os dois valores desconhecidos

`aztec_invasion = random` e `culture_conversion = faster_melting_pots` vêm de outro mod, pelo `settings.txt`. No AGOT os testes são `value = off` e `value = rare`; com valor desconhecido nenhum vale. Efeito em script: no anfitrião a conversão de cultura fica ligada como `vanilla`; no convidado, no padrão do mod, fica `off`. É mais uma diferença de regra, lenta. Se isso quebra o envio das outras nove, os arquivos não dizem. O rascunho do ramo `regras-ck2` (commit 9b9b71d) faz o AGOT aceitar os dois valores com o efeito do padrão; continua válido e entra na proposta abaixo.

### d) Regras que só o código do jogo lê

20 das 76 regras definidas nunca aparecem em script: `dejure_drift`, `dejure_drift_duration`, `vassal_republics`, `vassal_theocracies`, `demesne_size`, `vassal_limit`, `raiding`, `siege_assaults`, `shattered_retreat`, `defensive_attrition`, `army_movement_lock`, `diplo_range`, `diplo_assassination`, `invitation`, `grant_independence`, `interfaith_marriages`, `matrilineal_marriages`, `pagan_reformation`, `non_aggression_pacts_block_factions`, `conclave_education_focuses`. Quatro delas estão entre as 11 do anfitrião. Script nenhum alcança essas. `provincial_revolts` e as regras de doença também têm parte no código.

### O que é viável

**1. Sem mexer no mod, hoje: começar sempre por um save.** O anfitrião cria a campanha, com as regras que quiser, pausa no primeiro dia e salva. Fecha, abre a rede carregando esse save, o convidado entra e escolhe o personagem. O convidado recebe o arquivo do anfitrião: regras, nomes, brasões e marcas iguais. Cobre as causas 1 e 3 de uma vez, inclusive as regras do código. É o mesmo efeito que vocês já viram ao carregar depois do desync, feito antes dele. Risco: nenhum para o mod. Custo: dois minutos por campanha. A dificuldade (causa 2) continua precisando ser conferida à mão, porque não vai no save.

**2. Pelo mod: o padrão de cada regra passa a ser o valor que o Arthur usa.** O padrão é a primeira opção de cada regra em `common/game_rules/00_game_rules.txt` (nenhuma usa `default = yes`). Reordenar as opções de 9 regras e juntar o rascunho dos dois valores desconhecidos faz com que "tudo no padrão" no convidado seja igual ao que o anfitrião joga, em script e no código, mesmo que as regras nunca cheguem. Mexe em um arquivo, cerca de 11 blocos, sem tocar em evento.
- Risco: muda o padrão para todo mundo que instalar o mod, inclusive em partida solo. É escolha de jogo (menos doença, sem revolta de província, aventureiros raros, repúblicas e teocracias vassalas liberadas), então é decisão do Arthur.
- Limite: só protege esse conjunto. Se o anfitrião mudar outra regra, a diferença volta.
- Suposição sem prova: que o convidado, sem receber regras, usa o padrão do mod. O save dele aponta para isso (nenhuma regra fora do padrão), mas só o teste em rede confirma.

**Recomendo a 1 já, e a 2 só depois do teste com tudo no padrão confirmar que a causa é regra.** A 1 não depende de saber a causa.


## O que não foi feito

- Nenhuma mudança no mod.
- Não li o resto de `on_actions` linha a linha atrás de outras leituras de máquina; a busca foi por palavra (`multiplayer`, `difficulty`, `has_dlc`, `any_player`, `random` em gatilho, `has_game_rule`).
- Não comparei `has_dlc`: são 1.773 usos, 36 a menos que no AGOT 2.2. Em rede valem os DLCs do anfitrião.
