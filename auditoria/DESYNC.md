# Desync do primeiro dia

> 24/12/2026: `DESYNC-MAPA.md` relê os dois saves e corrige três pontos daqui: o sorteio começa o dia 4/3 igual, o indício da doença vale, e o nome do título não vem de regra.

## Primeira evidência real (teste-13, 23/12/2026, início em 3/3/8299)

Dois saves da mesma partida e do mesmo dia (4/3/8299): o do anfitrião e o do convidado. Substitui a hipótese antiga, que está abaixo.

**Provado pelos saves**
- O dia 0 saiu igual: mesmos 27.106 personagens e 2.596 sementes de eventos e focos iguais, inclusive as de tudo que nasceu em 3/3.
- Todo evento agendado que disparou em 4/3 saiu com outra semente. A separação acontece no primeiro dia que passa, antes ou durante os disparos dele. Joffrey e Margaery, a guerra do Mace, nomes e casamentos diferentes são consequência.
- As regras gravadas são diferentes. Anfitrião: 11 fora do padrão. Convidado: nenhuma.
- As regras do anfitrião vêm do `settings.txt`, comum a todos os mods. Duas têm valor que o AGOT não conhece: `aztec_invasion = random` e `culture_conversion = faster_melting_pots`.

**Suspeita, hoje incerta (ver a revisão abaixo): o convidado jogou com as regras no padrão**
- `6063` (doença) sai de `on_yearly_pulse` e tem metade da chance com `non_epidemic_diseases = fewer`. Estavam agendados 2 no anfitrião e 10 no convidado. É indício, não prova: a amostra é pequena.
- Também leem essas regras eventos testados todo dia: `6500`, `6501`, `55000`, `55001`, `pirate.3`, `wildling.3`, `RIP.11706`, `ZE.15000`, `SSI.1`, `SSI.3`.
- Explicaria por que salvar, sair e carregar resolve: o save leva as regras para todos.

**Hipótese, sem prova:** os dois valores desconhecidos impedem as regras de chegar ao convidado. Explicaria por que os outros mods, que conhecem esses valores, não têm o problema.

**Descartado ou sem relação aparente**
- Idioma do anfitrião: inglês. O nome "Essaria" / "Rhaesh Khadokh" vem, provavelmente, de `cultural_title_names`, regra que o AGOT não tem e que ficou no settings.
- 478 personagens com DNA diferente: nos do history a variação também aparece entre sessões no mesmo PC. Parece ruído do carregamento.

**Revisão no mesmo dia: a hipótese das regras segue incerta e mais fraca**
- As regras são do lobby e quem decide é o anfitrião. O jogo tem um comando próprio para isso (`set_game_rules`). O bloco quase vazio no save do convidado não prova que ele jogou no padrão. Não há no PC outro save que se saiba ser de convidado para comparar.
- O indício da doença (2 contra 10) não vale. Os 12 personagens são da mesma fatia sorteada naquele dia (id com resto 31 na divisão por 84). Em solo, com `fewer`, há de 8 a 13 em 14 dias; 10 num dia só é muito para qualquer uma das duas regras.
- Resta um indício: `cultural_title_names`, regra que o AGOT não tem, parece ter valido "off" no anfitrião e "on" no convidado. É só nome de título e não prova o desync.
- Em 4/3 as cadeias comparadas têm os mesmos personagens e a mesma distância entre os sorteios nos dois PCs. Muda só o ponto de partida do sorteio. Não apareceu evento a mais nem fora de ordem nelas.
- Logo, o sorteio já estava diferente antes desses eventos. Os saves de 4/3 não mostram o que o mudou: pode ser regra, evento testado todo dia, IA ou o próprio motor.
- Não achei relato público de CK2 com essa causa. Os logs disponíveis não cobrem essa partida.
- Rascunho para o AGOT aceitar os dois valores: branch local `regras-ck2`, fora do develop, sem teste em jogo.

**Onde os sorteios se separam (24/12/2026)**
- **Fato:** nos dois saves os 27.077 personagens anteriores a 4/3 estão na mesma ordem. As pessoas criadas pela IA para casar seguem essa ordem.
- **Fato:** a primeira diferença ligada a sorteio está na posição 398, o personagem 199: a variável `physique_variable` vale 2 num PC e 1 no outro. Quem a muda por sorteio é a rotina de cinco em cinco anos (`HFP.20604`); efeitos de peso (`gain_weight_*`) também a mexem, mas somam 4 ou mais. O mais provável, então, é a rotina. Depois vêm os casamentos escolhidos pela IA (88063, 127300015) e, só na posição 849, a esposa a mais do barão 1879.
- **Fato:** todos os maridos dessas esposas têm id com resto 3 na divisão por 28, a fatia de personagens que a IA trata naquele dia.
- **Leitura provável:** o sorteio já estava diferente quando o dia 4/3 começou a ser processado. O estrago aparece na IA e na rotina do jogo, não num evento da configuração. A origem pode estar no carregamento, no dia 0 ou no começo do tique, e os saves não separam essas três.
- **Não prova** que a configuração inicial seja inocente: o dia 0 pode deixar o sorteio diferente sem mostrar, porque os eventos dele usam uma semente própria, que saiu igual.

**Testes, do mais curto ao mais longo**
1. Teste-13: ainda no dia 0, pausado, o anfitrião salva; todos fecham o jogo e abrem de novo (voltar ao menu estraga o multiplayer); ele carrega esse save em rede e jogam até o dia 10. Sem desync, a diferença nasce antes do primeiro dia e o save a corrige.
2. Ramo local `teste-sem-inicio`: sem os 25 eventos de `on_startup` e sem as 214 chamadas de evento do history. Se ainda der desync, a configuração por evento não é a causa.
3. Regras no padrão, como abaixo.

**Teste que decide**
1. O anfitrião volta todas as regras ao padrão no lobby. O convidado confere se vê as mesmas.
2. Mesma data, sem salvar, até o dia 10.
3. Sem desync: a causa são as regras. Com desync: cada um salva na hora e copia `logs` antes de reabrir o jogo.

**Se confirmar:** fazer o AGOT aceitar os valores que o CK2 base usa nessas regras. Nada foi mudado no mod ainda.

---

## Hipótese antiga (22/12/2026)

22/12/2026, ramo `develop`. **Nada daqui foi aplicado.** É leitura do código: não há log nem pasta de OOS de uma partida em rede, então a causa continua hipótese. Base: seção 1 de `LEVANTAMENTO.md` e `primeiro_dia.csv` (feita antes do corte das regiões).

## O que os registros mostram

- O AGOT Enhancement foi aberto em 22/12, por volta das 15h43. Ficaram só os arquivos de cache; nenhum save.
- O jogo grava os logs em `Crusader Kings II\logs`, comum a todos os mods, e as sessões seguintes, com outro mod, gravaram por cima. Não sobrou nada dessa sessão.
- Não há pasta de OOS em nenhum lugar.

## Onde procurar

Vocês salvam com 1 dia, saem e entram de novo, e a partir daí funciona. A cadeia do início tem 92 eventos no dia 0, 67 no dia 1 e 413 nos dias 2 e 3. Estes últimos rodam **depois** do recarregamento, sem problema relatado. Isso aponta para os dias 0 e 1 (hipótese).

No dia 0, `roberts_rebellion.1` monta o mundo de uma vez: artefatos, linhagens, títulos, famílias inteiras criadas por sorteio (`.150` e `.151`) e donos das ruínas (`unoccupied.1`). Se um único sorteio sair diferente em uma máquina, todos os seguintes saem diferentes.

## Primeiro passo: um teste, sem mudar o mod

1. As mesmas pessoas, a mesma data, começando do zero, sem salvar, até o dia 5.
2. Repetir em outra data. Se falhar em uma e não na outra, a diferença entre as duas limita a busca.
3. **Quando der desync, ninguém abre o jogo de novo antes de copiar** a pasta `Crusader Kings II\logs` e a pasta de OOS, se houver, de cada pessoa.

Comparar os arquivos das duas máquinas mostra o que divergiu primeiro.

## Mudanças propostas, do menor para o maior risco

| # | Mudança | O que muda no jogo | Risco |
|---|---|---|---|
| 1 | Avisar em rede para não usar a regra de casamento da IA em "custom": `GR.566` depende de quem é o anfitrião | Nada | Nenhum |
| 2 | Tirar da cadeia do dia 0 o que não se aplica à data, testando a data antes de chamar | Nada, se cada teste repetir a condição do próprio evento | Baixo |
| 3 | Passar para o dia 2 ou 3 os enfeites que ninguém lê no dia 0: rivalidades (`dynastic_rivalry.200` a `.204`), guildas (`wildfire.40`), traços de combate | Aparecem dois dias depois | Baixo a médio: conferir quem lê cada resultado antes |
| 4 | Dividir `.150` e `.151` em grupos, um por dia: reis, duques, condes, barões | Famílias aparecem ao longo dos primeiros dias | Médio: quem morre ou casa antes da sua vez |
| 5 | Trocar os laços com sorteio de `.150` e `.151` por quantidade sorteada uma só vez | Famílias um pouco diferentes; mesma média se bem calculado | Médio |
| 6 | Criar as famílias no history, e não por evento | As mesmas famílias em toda partida nova | Alto: milhares de personagens em 22 datas |

**Atenção aos itens 3 e 4:** se a causa for um sorteio que diverge, atrasar só empurra o desync para o dia 2 ou 3. Eles ajudam se a causa for o excesso de trabalho no mesmo dia. É o teste que diz qual é o caso.

## Recomendação

Fazer o teste primeiro. Os itens 1 e 2 podem entrar sem ele. Do 3 em diante, só com os arquivos do desync em mãos: sem eles, seria mudar o começo de todas as partidas no escuro.

## Dia 0 em multiplayer: nada decidido por quem é jogador (aplicado, candidata teste-4)

Sem teste em jogo. O ramo `desync-dia0` guarda o primeiro protótipo.

**Fatos**
- Todos os sorteios do script usam a semente do jogo. O que quebra isso é uma máquina sortear um número diferente de vezes. Várias decisões do dia 0 dependiam de **quem é jogador** no instante zero:
  1. `roberts_rebellion.1` só cria cônjuge para governante sozinho na casa se ele for da IA;
  2. `maintenance.59` (`any_player`) marca as regiões ativas conforme a capital dos jogadores, e `.151` lê isso, junto com `ai = no`, para decidir a chance de parar de criar filhos e irmãos;
  3. `combat_trait.8` roda no dia 0 para jogador e nos dias 1 a 3 para a IA;
  4. **o mais pesado:** logo no começo de `.1`, cada **jogador** sem meistre ou sacerdote ganha um, criado com dezenas de sorteios, antes de todos os outros sorteios do dia;
  5. controle de cargos, Proclamações Reais, casamentos nômades e fé sincrética só são disparados para a IA.
- O próprio AGOT avisa, em `roberts_rebellion.2`, que `any_playable_ruler` não funciona no primeiro dia para personagens do criador de governantes.
- Quem recebe, segundo o history (`ferramentas/familias_dia0.py`, aproximado):

| Início | `.150` governantes | `.150` cortesãos, no máximo | `.151` governantes | desses, sozinhos na casa |
|---|---|---|---|---|
| 7898 | 594 | 152 | 664 | 58 |
| 8043 | 467 | 185 | 640 | 80 |
| 8157 | 391 | 165 | 549 | 52 |
| 8259 | 211 | 80 | 655 | 52 |
| 8282 | 60 | 80 | só culturas distantes | - |
| 8300 | 36 | 53 | só culturas distantes | - |

- No save de 7900 há 14.506 personagens de fora do history nascidos antes de 7898: 2.009 parentes e 803 cônjuges de gente do history. O resto tem outras origens, entre elas o próprio jogo.
- Alquimistas: até 80 comandos de criação em `wildfire.40`, com condição de ano, sem leitura de jogador. Ruínas: personagens de atributos fixos, sem leitura de jogador.

**Hipótese:** no instante zero, os PCs podem não concordar sobre quem é jogador. Se for assim, os pontos acima bastam para um desync. Não há arquivo de OOS que confirme.

**Opções**

| Opção | Ganho | Perda | Não resolve |
|---|---|---|---|
| (a) famílias fixas no history | Sem sorteio nas mães | 9.728 pessoas a mais (+43% de personagens, uns 2,9 MB no tamanho médio atual) | Irmãos e filhos: criados para uma época, eles passariam a existir nas seguintes e mudariam herdeiros |
| (b) espalhar por meses | Menos trabalho no dia 0 | Semanas com casas incompletas | O sorteio que diverge só muda de dia |
| (c) só para quem precisa | `.151` cai de 664 para 58 governantes em 7898 | Menos irmãos e filhos, casas mais frágeis | Cônjuges dos governantes continuam |
| (d) regra de jogo | O anfitrião escolhe | Mais uma opção para explicar | Sozinha, nada |

**Aplicado, só com `multiplayer = yes`** (`ferramentas/dia0_mp.py`)
- Os pontos 4 e 5 passam para o dia 1, no evento novo `roberts_rebellion.160`, quando a partida já está correndo. O meistre e o sacerdote do jogador chegam com um dia de atraso.
- Os traços de combate saem no dia que a idade manda, para todos.
- A chance de parar de criar filhos e irmãos não olha mais a região dos jogadores. Regiões distantes ganham um pouco mais de parentes que em single player.
- Governante sozinho na casa não ganha cônjuge só por ser da IA: ninguém ganha. São no máximo 80 por época.
- As regiões ativas são marcadas de novo no dia 1.
- Regra de jogo `initial_families`, só em multiplayer: **completas** (padrão), **reduzidas** (a opção (c) da tabela) ou **desligadas**, como o `Generate Families` do CK2 original.
- Em **desligadas**, `.1` não chama `.150` nem `.151` para governantes, cortesãos ou barões. `valyria.999` tem famílias próprias, mas só roda antes de 7886, fora dos 22 cenários.
- **Risco das desligadas:** pelo history, de 20 a 72 governantes por época (58 em 7898, 27 em 8300) não têm filho nem parente vivo da casa. Se um jogador escolher um deles e morrer cedo, a partida acaba. Entre os personagens de destaque dos cenários: Aurion (7898), Argilac e os khals 600221 a 600224 (7974), Bellegere (8157), Maelys (8259), Howland Reed e Petyr Baelish (8282), Mance, Pono e Petyr (8299), Jon, Sigorn, Pono e Petyr (8300). Alguns já ficam assim hoje: Maelys, Aurion e Petyr estão nas exceções do próprio AGOT, e depois de 8260 só culturas distantes ganham parentes.

O script resolve `multiplayer = no` e compara o evento com o de antes: igual.

**Regra igual em todos os PCs:** o evento lê a regra com `has_game_rule`, como o próprio `.1` já faz no dia 0 e como fazem as regras de multiplayer do jogo base. Não dá para provar por script que a escolha do anfitrião chega aos outros: conferir no lobby.

**O que ainda lê jogador nos dias 0 e 1, e por que fica**
- Só janela ou aviso: `feast_for_crows.999`, `mega_wars.3`, `.7`, `.30`, `.32` a `.36`, `maester.5`, `free_cities.219`, `REP.905`, `faction_event_new.90`, `HF.20233`, `GR.566` a `.569`.
- Protege o jogador de ser escolhido ou alterado: `valyria.998` (dia 0, cenários valirianos), `nightswatch.7`, `REP.907`, `religious.95`, os triarcas em `roberts_rebellion.2`, `free_cities.220` e `.222`.
- Só age no próprio jogador: `customizer_houses.1` e `.2`, `high_valyrian.1`, `roberts_rebellion.2` (espada, ovo, guerra civil).
- IA por definição: `maintenance.50`, `maester.41`, `nightswatch.6`.
- Morte de governante e empréstimos: `45341`, `38072`, `bankruptcy.36`. Não são do começo; só passam por ali.
- `maintenance.59` também roda no início de cada carregamento e só grava marcas globais.
- `maester.5` e `valyria.998` são os dois do dia 0 que ainda podem mudar o mundo: prestígio no aviso e a escolha do condado.

**Roteiro de teste em rede**
1. Os dois com a mesma versão (checksum igual no menu), época 7898, regra em Completas. Conferir no lobby se a regra aparece igual para os dois.
2. Escolher governantes, iniciar e deixar correr até o dia 5, sem salvar.
3. Se der desync: copiar `logs` e a pasta de OOS dos dois PCs antes de reabrir. Anotar o dia.
4. Repetir com Reduzidas e, se ainda falhar, com Desligadas. Se só Completas falhar, o problema está na criação das famílias.
5. Repetir em 8300, que quase não cria famílias.
