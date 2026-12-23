# Auditoria estática do AGOT 2.2

Feita em 22/12/2026 sobre a base v0.1.0. Este relatório descreve a base; as correções posteriores estão no CHANGELOG. Nada foi testado em jogo. Os caminhos abaixo partem de `mod/AGOT Enhancement/`.

**Como ler:** "erro" é uma referência quebrada que a leitura dos arquivos comprova. O efeito dela em jogo é hipótese, salvo onde está dito. "Aviso" é resíduo, código sem uso ou algo que pode ser intencional.

## Resumo

- 12.310 eventos, 487 decisões, 25.066 personagens, 5.296 títulos e 22 datas de início lidos.
- **494 erros** (`auditoria/erros.csv`) e **3.565 avisos** (`auditoria/avisos.csv`).
- Chaves e aspas: nenhum desequilíbrio nos scripts do mod.
- O Validator rodou em 22/12/2026, depois desta auditoria (ver "Validator").

| Erros por tipo | Quantidade |
|---|---|
| Textos ausentes | 273 (110 opções, 84 eventos, 36 dicas, 19 de decisões, 24 outros) |
| Título com dono morto na data de início | 84 casos, em 28 títulos |
| Chamada a evento que não existe | 80 chamadas, 28 IDs |
| Traço, modificador, opinião, título, sociedade ou outro item inexistente | 34 |
| Imagem ou sprite ausente | 15 |
| Genealogia impossível (só dragões) | 4 |
| Personagem de cenário já morto | 3 |
| ID de evento duplicado | 1 |

Nenhum dono de título ainda não nascido foi encontrado nas datas de início.

## Os 10 mais importantes

1. **Dois eventos com o ID `dragon.2399`.** `events/dragon_events.txt:5628` (o marechal recusa a ordem) e `:5649` (o dragão fica selvagem). A única chamada, `events/on_action_events.txt:12215`, quer o segundo. Se o jogo ficar com o primeiro, o dragão sem dono não vai para o covil.
2. **28 títulos começam com dono morto.** Os piores: `history/titles/b_qohorwalls.txt:5` (21 das 22 datas), `d_wolf_pack.txt:9` e `d_stormbreakers.txt:16` (12 datas cada, companhias mercenárias), `c_goodbrook.txt:48` (4 datas).
3. **Aviso à família e ao novo suserano nunca chega.** `events/dragon_events.txt:20661` e `:20674` chamam `slavery.182` e `slavery.183`, que não existem. Os certos parecem ser `dragon.182` e `dragon.183`, no mesmo arquivo (linhas 20735 e 20747), que também estão sem texto.
4. **Recompensa dos vassalos após conquista não acontece.** `common/cb_types/AGOT_cb_types.txt:2258`, `:3382` e `:6490` chamam `ambition.600`, que não existe.
5. **Herança de Nymeria incompleta.** `events/on_action_events.txt:14726` e `:14740` chamam `rhoynish_wars.2` e `.3`; não há nenhum evento `rhoynish_wars`.
6. **Personagens mortos na tela de cenários.** `common/bookmarks/00_bookmarks.txt:304` (Mors Martell, morto 13 anos antes), `:332` (Mara Martell, 7 anos) e `:469` (Dickon, 19 anos).
7. **Opiniões que não existem, então a penalidade não se aplica.** `events/tournament_events.txt:8036` (escândalo, 5 usos) e `:11266`, `events/wildfire_events.txt:8276`, `events/HF_warrior_lodges_hunting_events.txt:1312` (o nome certo parece ser `opinion_left_me_to_die`).
8. **Expulsão da Cidadela sem efeito.** `events/maester_events.txt:6508` aplica `expelled_from_citadel`, que não está definido.
9. **Cadeias cortadas pela metade.** Nascimento estranho em `events/HFP_pregnancy_events.txt:3328` e `:3332`, e as visões dos herméticos em `common/scripted_effects/00_scripted_effects.txt:9795` a `:9932`.
10. **Eventos visíveis com texto ausente.** 84 descrições e 110 opções mostram o código na tela. Exemplos: `events/assassins_events.txt:10`, `events/clash_of_kings_events.txt:7902`. Uma parte pode ser evento de teste.

Das 80 chamadas quebradas, 29 (`38182`, `38188` e `38190`) são inofensivas: eram avisos de traço que o próprio jogo base também comentou.

## Avisos que valem saber

- 736 condições citam religiões, culturas, traços e outros itens do jogo base que o AGOT não tem. São sempre falsas; é peso morto, não defeito. Outras 62 chamadas a eventos inexistentes estão em código que nada chama.
- 175 eventos nunca são chamados e 233 flags são lidas mas nunca gravadas.
- 1.798 nomes ou descrições de títulos, construções, modificadores, traços e opiniões sem texto. Muitos são internos.
- 96 títulos ficam com dono morto em alguma parte do período jogável, fora das datas de cenário incluídas.
- O descritor não substitui `common/stories` nem `common/monarchs_journey`, então dois arquivos do jogo base seguem carregando. Efeito provável: nenhum.

## Comparação com o jogo base

O executável da Oficina é o **CK2 3.3.5.1**, compilado em 21/09/2021. O `ChangeLog.txt` instalado só vai até a 3.3.3, então não há notas oficiais das correções 3.3.4 e 3.3.5. Sem uma cópia limpa da 3.3.3, não dá para separar o que o AGOT mudou do que ele deixou de atualizar.

Entre os eventos de mesmo ID, 3.103 são iguais, 1.589 quase iguais e 2.697 diferentes. A lista completa está em `auditoria/comparacao_jogo.csv`. Em 112 blocos quase iguais o jogo tem uma proteção ou limpeza que o AGOT não tem (`auditoria/hipoteses_versao_antiga.csv`):

- **Apoiado por nota oficial (3.1.0):** 9 eventos de linhagem não verificam se a linhagem está ativa: `events/HF_bloodline_events.txt:480`, `:784`, `:973`, `:1020`, `:1067`, `:5446`, `:6043`, `:6927` e `:11198`. A nota diz que o jogo corrigiu "Bloodline-related events" sem essa verificação, sem listar os IDs.
- **Provável erro:** `events/rip_eternal_life_events.txt:1954`, na busca pela imortalidade: ao ser preso, o AGOT repete `RIP.21100`; o jogo repete `RIP.21110`, o próprio evento.
- **Hipótese:** cerca de 50 eventos de infância e adolescência (`ze_childhood_events.txt`, `ze_adolescence_events.txt`) não excluem incapazes, e parte deles também não exclui prisioneiros.
- **Decisão dos autores, não versão antiga:** a limpeza após duelos em `hf_warrior_lodge_legends_events.txt` e os contadores de comandante em `HF_battle_events.txt` estão comentados de propósito.

## Desempenho (hipótese estática)

O peso em `auditoria/desempenho.csv` é uma estimativa para ordenar, não uma medição.

- **Pulso anual:** 122 eventos fixos, contra 52 no jogo base. Pulso de 2 anos: 25 contra 8. É o candidato mais amplo.
- **Varredura de todos os personagens em eventos de pulso:** `events/cadet_event.txt:1363` (`cadet.16`, busca dentro de busca), `events/mnm_artifacts_events.txt:13962` (`MNM.9999`, a cada título de rei ou imperador marcado que troca de dono), `events/dragon_events.txt:2482`, `events/kingsguard.txt:3434` e `:64` (este só quando morre o comandante da Guarda Real).
- **587 eventos sem `is_triggered_only`**, testados o tempo todo; 45 deles também sem `mean_time_to_happen`. Os mais pesados: `events/essos_events.txt:6152`, `events/job_marshal.txt:368`, `events/plot_events.txt:5331`. Só 11 fazem varredura global no gatilho, e os que conferi têm filtro antes.
- **Decisões:** estão bem. Só 8 pontos com varredura global, todos leves.

## Validator

Audax Validator 1.38.12, todas as opções ligadas, sobre a cópia instalada do AGOT, idêntica à base. Deu 58.395 avisos. Saída completa em `auditoria/validator/agot.txt`.

| Origem | Avisos |
|---|---|
| Já existem no jogo original, em arquivos do jogo | 478 |
| Já existem no jogo original, em arquivos que o AGOT copiou | 1.484 |
| Textos do jogo original que só falham com o AGOT carregado | 31.822 |
| Só do AGOT | 24.612 |

Os 31.822 são textos de eventos do jogo que citam personagens ou títulos que o AGOT não define. Pela leitura, são inofensivos enquanto esses eventos não rodarem.

### Erros novos, que a auditoria não tinha: 80

| Tipo | Quantidade | Onde |
|---|---|---|
| Artefato inexistente | 37 | `events/HF_warrior_lodge_powers_events.txt:4257` (coroas e cetros africanos), `common/scripted_effects/00_scripted_effects.txt:17171`, `events/HF_coronation_events.txt:13256` |
| Melhoria de maravilha inexistente | 27 | `events/evil_events.txt:1193`, `events/HF_religious_events.txt:34`, `common/execution_methods/00_execution_methods.txt:936`, `events/siege_events.txt:67` |
| Ambição inexistente (`obj_strengthen_religion`) | 6 | `common/cb_types/01_cb_types.txt:1378` e outras 5 linhas |
| CB inexistente (`depose_antipope`, `viking_invasion`, `new_crusade`) | 4 | `events/HF_coronation_events.txt:4096` e `:14536`, `common/council_voting/10_special_cases.txt:10` |
| Trama inexistente (`plot_dynasty_claim`) | 3 | `common/cb_types/AGOT_cb_types.txt:4946`, `events/plot_events.txt:26166` e `:26209` |
| Rota de comércio inexistente | 2 | `common/holding_types/00_holding_types.txt:57`, `events/dothraki_events.txt:5628` |
| Província 533 com dois arquivos de history | 1 | `533 - Blackpool.txt` e `533 - Lizard Head.txt` |

### Prováveis erros, a conferir

São 5.893, em 2.979 linhas diferentes, sem repetir a auditoria. O Validator às vezes erra o escopo, por isso são hipótese até alguém ler cada trecho. Muitos são o mesmo efeito compartilhado contado uma vez por chamada.

- Comando ou condição fora do lugar: por exemplo, condições de título ou de província usadas em personagem, como `has_title_flag` e `has_building`.
- Escopo inválido: `FROMFROM` e `FROMFROMFROM` que não existem naquele ponto.

### Avisos

- 5.507 no history: morte ausente, idades de casamento e de pais, gêmeos.
- 5.320 textos com chave repetida e 1.849 textos ausentes.
- 501 chamadas de evento com o tipo errado, como `character_event` para uma carta. O evento existe.

Lista dos 22.882 novos, com gravidade e origem: `auditoria/validator/triagem.csv`.

## O que ficou sem verificar

- **Validator:** os avisos de escopo e de comando foram lidos por tipo e amostra, não um a um.
- Escopos (ROOT, FROM, PREV), valores e lógica de cada evento.
- Qual evento o jogo mantém quando o ID é duplicado, e o que faz com título de dono morto.
- Mapa, posições, modelos 3D, sons e músicas. Imagens só foram conferidas pela existência do arquivo.
- As traduções em espanhol e francês. Só conferi se cada texto existe, não se está em todos os idiomas.
- `any_artifact_owner`, `any_pretender`, `random_pretender`, `random_unknown_plotter` e `random_artifact_owner` (61 usos): o AGOT usa, mas não aparecem no jogo base nem nas regras do Validator. Podem ser válidos.
- Travamentos, tempo por dia e consumo de memória, que exigem o jogo.

## Refazer

`python ferramentas/auditar.py`, `desempenho.py` e `comparar.py` recriam os CSV. Eles só leem o mod e o jogo. Os números acima vêm da versão desses scripts neste commit.
