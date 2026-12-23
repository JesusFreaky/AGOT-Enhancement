# Início do jogo: janelas, eventos e history

23/12/2026, ramo `develop`. **Fato** é o que está no código ou no registro do jogo. **Hipótese** está marcada. A migração da seção 4 é só proposta.

Listas: `primeiro_dia.csv` (cadeia de eventos até o dia 10), `janelas_dia1.csv` (janelas dessa cadeia), `janelas_history.csv` (janelas chamadas pelo history, por data).

## 1. As janelas do começo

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
- **Hipótese:** é o motor do CK2 que demora a aplicar a amizade escrita no history. Não há como provar pelo código, e não sobrou save do teste.
- **Fato:** 9 vínculos têm data em que o dono ainda não tinha nascido: Vhagar (Visenya), Vermithor, Silverwing, Terrax, Nessarion, Urrax, Vassarion, Rovax e Neltharion. Balerion e Morghon têm datas corretas; se também demoram, a data não é a causa.
- **Fato:** os cinco dragões Targaryen de 7898 nasceram antes de Pedra do Dragão ter dono (7886), e o bloco do nascimento é o que os leva para a corte. **Hipótese:** isso pode atrasar a ida para a corte.
- **Montador sem traço não é erro.** Daemon ganha `dragon_rider` no dia em que faz 15 anos e Laenor, aos 18. Os outros são crianças. Têm o dragão, mas ainda não montam; a decisão de domar abre aos 14.

- **Fato (teste em jogo de 23/12, versão teste-1):** no dia 1 de 7898, Aenar não tem amigo nenhum. O vínculo do history não vale no começo.

**Aplicado, sem teste em jogo:** `roberts_rebellion.1` repete no dia 0, antes de tudo, os vínculos que o history define até a data inicial (`common/scripted_effects/AGOTE_dragons.txt`, 51 vínculos, ordem fixa, sem sorteio). Só vale com os dois vivos e ainda sem o vínculo. Fica de fora com dragões desligados ou no começo alternativo.

- O arquivo é gerado do history por `ferramentas/vinculos_dragoes.py`. Mudou um `add_friend` de dragão, rodar de novo.
- A espera de 7 dias de `dragon.82` continua inofensiva: ele só vale para montador sem dragão.
- Efeito a mais: no dia 1, `dragon.0` entrega o chicote ao amigo do dragão. Sem amigo nesse dia, o chicote ficava com o dragão; agora vai para o dono.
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
- **Fato:** nos saves de 7900, 7905 e 7910, de versões anteriores à mudança, Winterwood tem 2 dos 4 níveis. Os outros templos têm todos. A perda já existia antes de o bosque ir para o history. Causa não encontrada.
- **A verificar:** se o vínculo pedido no dia 0 adiantou algo ou se o que vale é o do history. A prova por script compara os arquivos, não o que o jogo mostra na tela.

Nenhum passo mexe nos sorteios das famílias, que continuam os principais suspeitos do desync.
