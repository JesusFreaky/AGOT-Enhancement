# Levantamento: desync, regiões, history e conteúdo inútil

Data: 2026-12-22. Base: AGOT 2.2 (`v0.1.0`). Nada do mod foi alterado e nada foi testado em jogo.

- **Lido** quer dizer que está nos arquivos ou no log do jogo.
- **Hipótese** quer dizer que depende de como o motor se comporta e precisa de teste.

Caminhos relativos a `mod/AGOT Enhancement/`. As listas em CSV usam `;` e ficam nesta pasta.

## 1. Desync do primeiro dia

### O que há de registro

- Não existe pasta nem arquivo de OOS. `A Game of Thrones/logs/randomlog.log` existe, mas está vazio.
- Os logs de 22/12, 14:02, são do AGOT aberto em **um jogador**, em 7898, no CK2 3.3.5.1. Não mostram desync, só erros de carga (seção 5).

### Como o início funciona (lido)

- `on_startup` tem 26 eventos ativos (`common/on_actions/00_on_actions.txt:3`).
- Um deles, `roberts_rebellion.1` (`events/roberts_rebellion_events.txt:10`), monta quase o mundo todo em uma só execução de cerca de 5.480 linhas, no dia 0.
- Seguindo as chamadas até o dia 3, a cadeia chega a **572 eventos**: 92 no dia 0, 67 no dia 1, 309 no dia 2 e 104 no dia 3. Desses, 47 criam personagens, tropas, linhagens ou artefatos, 180 têm sorteio e 69 varrem o mundo.
- O número é um teto: conta todos os caminhos possíveis, inclusive os que só ocorrem se alguém morrer ou duelar.
- Lista completa: `primeiro_dia.csv`.

### Suspeitos, em ordem

| # | Evento | O que faz | Por que é suspeito |
|---|---|---|---|
| 1 | `roberts_rebellion.151` (`events/roberts_rebellion_events.txt:6292`) | Gera filhos e irmãos, em `while` com sorteio, para cada governante sem família definida; em Westeros, também para os barões | Número variável de sorteios e de personagens criados por governante. Uma diferença mínima desloca todos os sorteios seguintes |
| 2 | `roberts_rebellion.150` (`:5900`) | Cria esposas e mães que faltam, para governantes, cortesãos e barões | Criação em massa com traços aleatórios no dia 0 |
| 3 | `roberts_rebellion.1` (`:10`) | Contrata meistre e sacerdote para **cada jogador**, distribui artefatos, cria linhagens, ajusta títulos | 44 pontos de sorteio e 38 varreduras de governantes em um só evento. Parte depende de quem é jogador |
| 4 | `unoccupied.1` (`events/unoccupied_province_events.txt:5`) | Cria os donos das ruínas: 205 comandos de criação no arquivo | Muita criação e troca de títulos no dia 0. Quantos rodam depende da data |
| 5 | `wildfire.40` (`events/wildfire_events.txt:1641`) | Monta as guildas de alquimistas | 60 pontos de sorteio e 51 `random_playable_ruler` |
| 6 | `valyrian_steel.998`, `nightswatch.999`, `slavery.4004`, `religious.65`, `faction_event_new.90` | Espadas, Patrulha, escravos, sincretismo, medo | Sorteio ou criação, muitos em laço, entre os dias 0 e 3 |
| 7 | `valyria.999` e `valyria.997` | Montagem da Valíria | Muito sorteio (84), mas só antes de 7886, fora dos 22 bookmarks |

Seis eventos dessa cadeia também não têm `is_triggered_only` nem intervalo: `mega_wars.3`, `wildling.1`, `pirate.1`, `pirate.199`, `religious.1` e `free_cities.17`. Além de chamados no início, podem disparar sozinhos. O log confirma os 45 eventos nessa situação, os mesmos da auditoria.

### Leitura do problema

- **Dependência local:** não achei nenhum efeito do início que leia algo da máquina de cada pessoa. `CM.10002` se desliga em multiplayer. `GR.566` (`events/game_rule_events.txt:6468`) usa `is_multiplayer_host_character`, mas só com a regra de casamento da IA em "custom". Vale evitar essa opção até testar.
- **Por que salvar e entrar de novo resolve (hipótese):** no começo, cada computador monta o mundo por conta própria e roda os mesmos sorteios. Ao carregar um save, todos recebem o mesmo mundo pronto. `scenario_initialised` impede que a montagem se repita.
- **Correção sugerida (hipótese):** espalhar a montagem por alguns dias, trocar `while` com sorteio por quantidade fixa e passar para o history o que hoje é criado por evento. O corte de regiões também reduz a carga.
- **Teste que decide:** duas máquinas, mesma data, sem salvar, até o dia 5. Se houver desync, guardar a pasta de OOS antes de fechar.

### Flags de região (`maintenance.59`)

- `westeros_active`, `far_east_active` e as outras cinco são ligadas conforme a **capital de cada jogador**. Elas **não desligam** regiões: só alimentam dois gatilhos, `rules_in_active_region_trigger` e `located_in_active_region_trigger` (`common/scripted_triggers/00_scripted_triggers.txt:8691` e `:8730`).
- Esses gatilhos aparecem em 34 pontos fora de comentário e da própria definição: decisões menores da IA, poucos eventos e o número de filhos gerados no item 1. O resto do Extremo Oriente segue rodando normalmente.
- Jogador na península valiriana, no mar Dothraki ou em Ghiscar liga quase tudo.
- Nenhum comando desliga essas flags depois. Se o jogador mudar de região, a antiga continua ativa.

## 2. Corte das regiões

### Nomes reais

| Citado | No mod |
|---|---|
| e_jhogos_nai | `e_jkhalasar`, com `k_jogos_nhai` e `k_jhogwin` |
| e_Yi_Ti | `e_yi_ti`, com 8 reinos, entre eles `k_trader_town` e `k_the_five_forts` |
| k_the_shadow | `k_asshai` (e o titular `k_shadowlands`) |
| k_leng, k_moraq, k_sothoryos | iguais |
| k_gogossos | não existe; é `d_gogossos`, dentro de `k_basilisk_isles` |
| Asabhad | `k_asabhad` |
| Nefer e Thousand Islands | `k_nghai` |

### Tamanho

| Item | Sai | Observação |
|---|---|---|
| Províncias | 126 de 845 (15%) | sobram 719 |
| Títulos | 2 impérios, 17 reinos, 43 ducados, 126 condados, 406 baronias | `corte_titulos.csv` |
| Titulares com capital na área | 19 | 10 companhias mercenárias (`d_e_merc_inf_4` a `_13`), 7 chefias de religião reformada, `k_naath` e `d_winter_essos` |
| Personagens | 1.409 de 25.066 (6%) | `corte_personagens.csv`; 3 laços com quem fica |
| Dinastias só da área | 75 | |
| Culturas só da área | 12 | lengi, naathi, asabhadi, jogos_nhai, moraqi, zabhadi, vahari, brindlemen, gogossosi, asshai, shadowlander, nghai |
| Religiões só da área | 8 | nath_pagan, jogos_pagan, sothoryos_rel, corsair, lion_night, shadowbinders, gods_nghai, fish_gods |
| Locais sagrados | 93 entradas | `corte_locais_sagrados.csv` |
| Guerras históricas | 3 | Leng 7898, Yi Ti contra Leng 8157, Três Imperadores 8282 |
| Citações em scripts | 1.994 linhas | `corte_referencias.csv` |

### O que quebraria

- **Rota de comércio:** as 5 províncias de partida de `far_east_trade_route` estão na área. A rota morre inteira e Qarth, Ibben e Bayasabhad perdem essa renda. É preciso redesenhá-la.
- **Bookmarks:** dois personagens selecionáveis saem. Khiara the Great (`15055963`, Leng, `00_bookmarks.txt:19`) e Saathos Saan (`150982370`, ilhas Basilisco, `:446`).
- **Linhagem:** `khiara_the_great` tem como fundadora essa mesma Khiara.
- **Religiões que ficam, mas perdem um ou mais locais sagrados:** R'hllor, Deus de Muitas Faces, starry_wisdom, deuses das Bone Mountains e moonsingers, entre outras. Precisam de novos locais.
- **Mortos-vivos e Outros:** `cold_winds` tem eventos, decisões e CBs que citam a área (`others_invasion`, `war_dawn`, `call_for_aid_essos`).
- **Eventos:** 244 citam a área. A maioria está em `essos_events.txt` (223 citações). `far_east_events.txt` é só da região.
- **Decisões:** 19 citam a área; `become_jhattar`, `jogos_nhai_annex_clan`, `take_consort_leng_empress` e `create_k_basilisk_isles` perdem o sentido.
- **CBs:** `cb_liberate_nomad_duchy`, `dothraki_raid`, `duchy_adventure`, `others_invasion`, `peasant_revolt` e `war_dawn` citam a área e precisam de ajuste, não de remoção.
- **On_actions:** nenhuma citação direta.
- **Também citam a área:** início alternativo (86 linhas), objetivos (78), 21 surgimentos de artefatos, construções iniciais e tecnologia.

### Províncias que geram dúvida

| Província | Situação | Dúvida |
|---|---|---|
| 844 The Great Sand Road | fica (`k_hyrkoon`) | Está depois das montanhas; com o corte, vira ponta sem saída, ligada só a Samyriana |
| 684 Asthaor e 688 Jhogur | saem (`k_jhogwin`) | Ficam no litoral norte. Jhogur só se liga por terra a Asthaor, e Asthaor encosta em Matakur |
| 683 Matakur | fica | Perde três dos quatro vizinhos por terra; resta Kayakayanaya |
| 668 Karavana | sai | Vizinha direta de Jade Point, de Qarth |
| 720 Jade Gate e 721 Bawrashar | ficam (`d_jade_gate`, de Qarth) | São o norte da ilha de Moraq, não o continente. Com o corte de `k_moraq`, sobram sozinhas na ilha. Se saírem também, o corte passa a 128 províncias |
| 626 Naath | sai com `k_sothoryos`, que Arthur pediu para tirar | Fica muito a oeste, perto das ilhas do Verão, e é importante nos livros |
| Ilhas Basilisco e Sothoryos | saem, como pedido | Não ficam depois das Bone Mountains. São a base dos corsários e estão perto da rota para Volantis |

Asabhad fica na encosta leste, junto de Bayasabhad. Pela regra, sai.

## 3. Poda do history

### O ganho é pequeno

| Grupo | Personagens |
|---|---|
| Total | 25.066 |
| Vivos em 7898 | 1.707 |
| Nascidos depois | 21.544 |
| Mortos antes de 7898 | 1.815 |
| Desses, antepassados mantidos (três gerações) | 1.096 |
| **Sairiam** | **719 (3%)** |

O peso do history está em quem nasce **depois** de 7898, e esses são necessários aos bookmarks.

- **Títulos:** 6.395 das 27.724 mudanças datadas (23%) são de até 7898. Em 1.238 títulos seria preciso condensar o estado em um bloco inicial. Aqui há mais a ganhar que nos personagens.
- **Guerras:** correção de 22/12/2026: a contagem de 9 guerras antigas a tirar estava errada. Os 9 arquivos (7998, 7999, 8083, 8157, 8233, 8239, 8261, 8282 e 8289) estão inteiros comentados pelos autores, não têm efeito no jogo e ficaram como estavam.
- Nenhum título teria dono podado em 7898 ou depois.
- Quem fica cita 93 vezes quem sai (75 pais, 10 mães, 6 assassinos, 2 cônjuges). Essas linhas teriam de ser limpas.

### Linhagens com fundador que sairia

Como funcionam (lido): `roberts_rebellion.1`, a partir da linha 3739, cria cada linhagem no fundador. Depois inclui casas inteiras pelo número da dinastia. O fundador serve só de âncora: se não existir, **o bloco inteiro é pulado e a linhagem some**.

| Linhagem | Fundador | Descendentes vivos nos bookmarks | Dá para ligar direto? |
|---|---|---|---|
| garth_greenhand | 88151 Garth | sim, em todos; cobre 18 casas da Campina | sim, pelas casas, mas perde o nome do fundador |
| stark | 821059 Brandon | sim, pela casa (59) e pelos Karstark; ninguém pelo sangue registrado | sim, pela casa |
| lannister | 9001190 Lann | sim, em todos | sim |
| arryn | 900178 Artys | sim, em todos | sim |
| durrandon | 41544 Durran | sim pelo sangue; a casa acaba depois de 7998; Bolling entra pela dinastia 332 | sim, com cuidado |
| martell | 2000001 Nymeria | sim, só pela casa Martell (1) | sim, pela casa; Nymeria também é citada em `45341` e em um CB |
| hoare | 355066 Harrag | só até 7998 | sim |
| mudd | 600174399 Tristan | ninguém pelo sangue; 1 a 4 vivos pela casa | sim, pela casa |
| ironborn (Greyiron) | 5001508 Urras | **nenhum, em nenhum bookmark** | não há a quem ligar |
| justman | 600174432 Benedict | **nenhum** | não há a quem ligar |
| teague | 600174435 Torrence | **nenhum** | não há a quem ligar |

Targaryen, Blackfyre, Tully, Baratheon, Greyjoy, Reyne e Khiara têm fundador que fica. Detalhes por bookmark em `poda_linhagens.csv`.

**Erro novo:** a linhagem Greyiron é criada com o tipo `ironborn` (`events/roberts_rebellion_events.txt:4531`), que não existe. O definido é `ironborn_bl` (`common/bloodlines/00_bloodlines.txt:644`).

**Recomendação:** manter esses fundadores. São 11 personagens, e religar tudo traria risco sem ganho.

### Personagens antigos citados por ID

São 27, em 63 pontos (`poda_citados.csv`): 43 em `roberts_rebellion.1`, 7 na criação de casas, 6 nas armas de aço valiriano, 4 em `45341` e 3 em outros arquivos. O mais citado é `450998` "Valyrian Steel", um personagem técnico. Nenhuma definição de dinastia aponta para personagem.

## 4. Candidatos a conteúdo inútil

Só candidatos. Nada foi apagado. O motor pode chamar alguns itens sem passar por script.

| Candidato | Quantidade | Lista |
|---|---|---|
| Eventos sem caminho até eles | 161 de 12.310 | `inutil_eventos.csv` |
| Desses, com ID do jogo original | 115 | restos de sociedades guerreiras, batalha e religião |
| Arquivos de evento inteiros sem uso | 2 | `tutorial_events.txt`, `submod_freehold_setup_events.txt` |
| Efeitos e gatilhos de script sem uso | 295 de 1.247 | `inutil_scripted.csv` |
| Modificadores de evento não citados | 428, só 41 exclusivos do AGOT | `inutil_event_modifiers.csv` |
| Modificadores de opinião não citados | 366, só 35 exclusivos do AGOT | `inutil_opinion_modifiers.csv` |
| Apelidos não citados | 112 | `inutil_nicknames.csv` |
| Artefatos não citados | 31 | `inutil_artifacts.csv` |
| Arquivos vazios ou só com comentário | 69 | parte é proposital, para anular o arquivo do jogo |
| Arquivos idênticos repetidos | 513 grupos, 50 MB | quase tudo é gráfico; o jogo exige alguns nomes |
| Imagens de interface não citadas | 53, 1 MB | `inutil_imagens.csv` |

Leitura: o conteúdo morto por script é pouco. O peso em disco está em `gfx` (705 MB) e `music` (127 MB), e isso não afeta a velocidade da simulação. O ganho real de desempenho vem do corte de regiões e dos eventos anuais já apontados na auditoria.

## 5. O que o log do jogo acrescenta

O `error.log` de 22/12 tem 1.786 linhas. Itens que a auditoria não tinha:

- 67 avisos de efeito desconhecido e 55 de gatilho desconhecido. O log não diz o arquivo. Os mais comuns são `is_single_player_observer_mode` (19), `limit` usado como efeito (15), `NOT` como efeito (12) e `any_previous_holder` (9).
- `infidel_opinion` não é aceito em `common/event_modifiers/AGOT_modifiers.txt:1158`.
- `culture` não é aceito dentro de `prompt_name` em 6 lugares: `events/dragon_events.txt:1803`, `events/skinchanger_chain.txt:933`, `common/scripted_effects/00_scripted_effects.txt:4936` e `:4978`, `decisions/dragon_decisions.txt:1257` e `decisions/targetted_decisions.txt:5398`.
- `show_portrait` fora do lugar em 3 eventos.
- 51 províncias definidas sem nenhum pixel no mapa (886, 890, 1106 e outras). Nenhuma tem título.
- 220 repetições de província nas regiões `world_westeros` e `world_essos`.
- 5.889 avisos de chave de texto repetida.
- O log confirma `dragon.2399` duplicado, item 1 da auditoria.

## 6. O que não deu para verificar

- A causa do desync. Sem arquivo de OOS, a ordem dos suspeitos é uma avaliação.
- Quantos personagens cada evento cria de fato em cada bookmark.
- Se uma linhagem criada sem o fundador original mostra o nome certo na tela.
- Quais modificadores "não citados" o motor usa direto.
- Eventos com ID montado por variável, se houver.
- A que arquivo pertencem os 122 avisos de efeito e gatilho desconhecidos.

Scripts usados, em `ferramentas/`: `inicio.py`, `regioes.py`, `fronteira.py`, `corte.py`, `poda.py`, `inutil.py`.
