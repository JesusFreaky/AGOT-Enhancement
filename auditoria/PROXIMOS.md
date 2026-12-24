# O que ainda dá para melhorar

Levantamento de 23/12/2026 sobre a teste-5. Só leitura: o mod não mudou e nada foi testado em jogo.
**Fato** = lido no código ou contado no save. **Estimativa** = conta por script, sem medir tempo.
Fontes: `ferramentas/eventos.py`, `inutil.py`, `tamanho.py`, `desempenho.py` rodados de novo e os saves da partida de 22 anos (versão teste-2).

## Companheiros e viagens (`wikid.txt`), 23/12/2026 (teste-7, sem teste em jogo)

Um commit para cada; `git revert` desfaz. Script: `ferramentas/wikid_consertos.py`. Custos, chances, prêmios e mortes iguais; trecho de Valíria (80 a 125) idêntico.

1. **Vaga da missão da espada.** Volta na morte de quem a faz (45340), no fim da missão ou quando o aviso final (`wikid.51`, dia 1000 da viagem) acha que a pessoa saiu dela. Uma vaga presa há mais de 1.500 dias deixa de valer: isso recupera campanhas já travadas. O duelo não solta mais a vaga no meio da missão. Prisão não encerra a missão nem solta a vaga na hora.
2. **Intimidar os piratas:** o nome da marca era diferente do que a conversa lia.
3. **Canhões viram balistas** em inglês e espanhol; o francês já dizia "baliste". A pólvora dos piratas vira piche nos três idiomas. Em `wildfire.185`, o espanhol dizia pólvora onde o inglês diz fogo vivo: corrigido. Busca por canhão, pólvora, mosquete, arma de fogo e bomba em todos os textos: não resta nenhum.
4. **Sobras:** 12 blocos, 1 opção comentada e 18 textos do Mar de Jade e da viagem manual. Ficam a marca `touring_jade_sea` e três descrições, usadas pela viagem do aprendiz de alquimista.

**Valíria:** o Arthur decidiu não mexer nos eventos.

## Itens 1 a 5, aplicados em 23/12/2026 (teste-6, sem teste em jogo)

Um commit para cada; `git revert` desfaz qualquer um. Script: `ferramentas/itens1a5.py`.

| # | Como ficou |
|---|---|
| 1 | +5 de opinião por 20 anos. Alcance e efeito iguais |
| 2 | Mesmas condições em outra ordem, conferido por script. Testes por pessoa, com os atributos do save de 7920: `73557` −55%, `faceless.10` −75%, `nightswatch.1` −5%. Perto de 4% do total por ano (estimativa) |
| 3 | Saem 4 eventos, 1 título, 1 bandeira e 5 textos |
| 4 | Saem 10 linhagens e 9 construções que já tinham `always = no`. Nenhum script, history ou texto as cita mais |
| 5 | 14 culturas marcadas `used_for_random = no`. Continuam definidas, e ninguém do history as usa |

**A decisão `become_jhattar` ficou.** O personalizador de governantes não bloqueia a cultura dos Jogos Nhai, então um jogador ainda pode criar alguém que a use.

As tabelas abaixo são de antes disso.

## Lista por ganho e risco

| # | O quê | Ganho | Risco | Muda o jogo? |
|---|---|---|---|---|
| 1 | "Cresceram juntos": validade de 100 anos cai para 20 | Cerca de 15% do crescimento do save (estimativa) | Baixo | Pouco: +5 de opinião acaba antes |
| 2 | Testes baratos primeiro em `73557`, `faceless.10` e `nightswatch.1` | Os três somam até 8% dos testes por ano; o ganho é só parte disso | Baixo | Não |
| 3 | Invasão dos homens listrados (brindlemen), que vem de Sothoryos, região cortada | Coerência | Baixo | Sim: ela deixa de acontecer |
| 4 | Restos dos povos cortados: linhagens, construções e decisões sem dono | Limpeza | Baixo | Não na campanha normal |
| 5 | Culturas cortadas ainda podem sair no mundo aleatório | Coerência | Baixo | Só no mundo aleatório |
| 6 | Retratos usados só por povos cortados: 88 arquivos | 16 MB | Médio | Só depois de 3, 4 e 5 |
| 7 | Miniaturas e cópias de retratos, cores do terreno (itens 5 a 7 de `tamanho/PROXIMOS.md`) | Cerca de 65 MB no disco, pouco no download | Médio | Não, se o teste visual aprovar |
| 8 | Rodar o Validator de novo | Achar erro nosso que os scripts não veem | Nenhum no mod | Não |
| 9 | Famílias reduzidas também em single player, como opção | Menos gente no mundo; não medido | Médio | Só para quem escolher |
| 10 | Elos de meistre viram contador | Perto de 1 MB no save | Alto | Pode mexer na sociedade |

Sugestão: 1 a 5 num pacote só, depois do teste da teste-5. O 6 vem em seguida. O 10 não compensa agora.

## 1. Otimização

### Os 15 maiores custos recorrentes

Estimativa com os 4.642 vivos do cenário de 8299. Total: 58,6 milhões de testes por ano, 34,1 dos eventos que rodam sozinhos e 24,5 dos pulsos. Numa partida os vivos passam de 16 mil, então o que é testado por pessoa pesa mais que na tabela.

| Evento | O que é | Mil testes/ano | Dá para aliviar? |
|---|---|---|---|
| `73557` | Cortesão capaz procura outra corte | 2.635 | Sim: "contente" e o ouro do suserano antes do resto |
| `dynasty.100` | Reivindicações entre reino e império | 2.289 | Já filtrado; número inflado |
| `HFP.20604` | Corpo muda com os hábitos, a cada 5 anos | 1.869 | Pouco; vem do jogo base |
| `faceless.10` | Recrutas dos assassinos | 1.183 | Sim: intriga 15 antes do resto |
| `nightswatch.1` | Voluntário para a Muralha | 1.128 | Sim: casado e já perguntado antes do resto |
| `Plus.151` | Sequestro | 1.031 | Não: depende do alvo no lugar |
| `MNM.10040` e `.10043` | Rivais e amigos na sociedade | 701 cada | Pouco; vem do jogo base |
| `high_valyrian.100` | Alta nobreza valiriana | 690 | Ler antes |
| `80062` | Rebeldes por província | 669 | Não: ritmo de revolta |
| `MNM.70030` | Visibilidade das sociedades secretas | 642 | Já filtrado; número inflado |
| `1999` | Traços de infância | 606 | Não |
| `seasons.10` | Estações | 599 | Não: é o sistema |
| `seasons.11` | Estações | 517 | Não |
| `TOG.1299` | Aventureiros | 514 | Pouco |

- **Tirados da tabela por estarem inflados:** `raid_events.98`, que para no primeiro teste para quem não saqueia; `mountain_clans.14` e `.1`, que valem em 7 das 716 províncias (de 3,6 milhões para cerca de 60 mil); e `wildfire.21`, que para se não há incêndio.
- **Os 35 que ficaram fora do espaçamento:** continuam certos onde estão. Reagem a plano, incêndio, revolta ou missão em curso (`ESPACADOS.md`).
- **Decisões da IA:** 8 ainda varrem o mundo, todas depois de filtros. Nenhuma pesa.
- **Mortes:** alguns eventos de `on_death` varrem todos os personagens. São ligados a cargos raros; ganho pequeno.
- **CBs e modificadores:** a contagem não cobre o que o motor avalia por conta própria.

### O que faz o save crescer

De 7910 a 7920 o save foi de 26,3 para 30,6 MB, 0,43 MB por ano (fato).

| Parte | MB em 7910 | MB em 7920 | Leitura |
|---|---|---|---|
| Mortos guardados (8.725 → 13.484) | 2,1 | 3,4 | O jogo decide quem guarda; não achei ajuste nosso |
| Relações entre pessoas | 2,5 | 3,5 | "Cresceram juntos" passou de 1.850 para 13.312 |
| Vivos (16.245 → 16.753) | 9,6 | 10,4 | População quase estável |
| Artefatos, elos incluídos | 0,96 | 0,98 | Parado |
| Marcas em pessoas (17.912 → 24.198) | 0,6 | 0,8 | Muitas pequenas; cosmético |

Tamanhos contados sem espaços, por isso somam menos que o arquivo.

- **"Cresceram juntos" (`reeducation.11`):** cada criança liga, por 100 anos e nos dois sentidos, a todas as outras do lugar com idade próxima. Vale +5 de opinião. Em 7920, 11.968 das 13.312 ligações eram entre pessoas sem terra. Foram cerca de três quartos das relações novas da década. Com a mesma taxa, tende a crescer por décadas.
- Marcas só cosméticas: duas de depuração (`DEBUG_RIP.*`) e a de concepção misteriosa.

## 2. Correção

- **Erros:** 18 na auditoria, todos já lidos: 4 ovos de dragão, 3 alarmes do controle de impostos e 11 frases escritas direto no evento. Nenhum quebra o jogo.
- **Órfãos das nossas mudanças:** nenhum achado. Os eventos que mudaram de classe só são chamados por outros que já estavam na lista de duvidosos.
- **Marcas lidas e nunca gravadas:** as 22 que o conferidor destaca são as mesmas de antes. A maioria vem do jogo base; são condições que nunca valem.
- **Invasão de Sothoryos (`invasions.1099`):** depois de 75 anos ainda pode criar um exército de homens listrados em Ghiscar ou Qarth. O tempo médio é de milhares de anos, e a regra de invasões fora da história desliga.
- **Mundo real:** 20 eventos citam termos do mundo real. Li um, e o termo estava só em nome interno. Falta ler os outros.
- **Validator:** vale rodar de novo. Desde o original mudaram 221 arquivos de evento, decisão e regra. Ele confere alvo e comando, que os nossos scripts só cobrem em parte. Espero de novo cerca de 3.500 alarmes falsos de cerco, então o útil é comparar com a lista antiga. Precisa usar o computador do Arthur e devolver a configuração do outro mod no fim.
- **Sem teste:** rede, dia 0 em fases, bosques e a influência de 0,3 e 0,5 na sociedade.

## 3. Poda

**(a) Sem uso comprovado por script**

| O quê | Quantidade | Tamanho |
|---|---|---|
| Efeitos e gatilhos | 16, dos quais 7 o executável cita e ficam | Poucos KB |
| Apelidos que nenhum script dá | 168 | Poucos KB |
| Linhagens dos povos cortados | 10 | Poucos KB |
| Objetivos, tipos de guerra e artefatos que nada cita | 9, 2 e 2 | Poucos KB |
| Construções de Nefer, Cinco Fortes, Sothoryos e Hyrkoon | 5 | Poucos KB; conferir a condição antes |

Isso limpa, mas não acelera o jogo. Bandeiras e imagens sem uso já saíram: sobraram 11 em dúvida, 1,7 MB.

**(b) Funciona, mas pouca gente perceberia**

- 88 arquivos de retrato, 16 MB: homens listrados, Jogos Nhai, ilhéus e Filhos da Floresta. Este último é 1 arquivo e deve ficar.
- 14 eventos do guru de Yi Ti e 1 dos Jogos Nhai: só valem se alguém da cultura aparecer.
- 14 culturas cortadas ainda podem ser sorteadas no mundo aleatório.
- Retratos romanos, mongóis e de mercadores parecem sobra, mas trocam arquivos de DLC. **Não tirar.**

**(c) Gosto do Arthur**

- Invasão dos homens listrados.
- Decisão dos Jogos Nhai: ninguém tem a cultura no history.

Sociedades, governos e empregos de conselho: todos são citados em algum lugar. Não achei nenhum inteiro sem uso.

## O que não foi verificado

- Quanto tempo de jogo cada item economiza.
- Se o jogo para sempre no primeiro teste que falha, que é a base do item 2.
- Se encurtar "Cresceram juntos" muda amizades ou casamentos da IA além dos +5.

## Pausa em 24/12/2026: começo do jogo no history e desync

Nada foi mudado no mod nesta etapa. Pergunta do Arthur: por que não fixar tudo no history, sem a configuração inicial do mundo?

**Levantamento do dia 0 ao 10: começado**
- `primeiro_dia.csv` foi refeito com a versão atual (756 eventos que podem rodar; dia 0: 90, 36 com sorteio; dia 1: 70, 32 com sorteio).
- Falta: separar em fixo, sorteado que pode virar fixo, impossível no history e dispensável; e contar personagens tocados. Base já pronta: seções 4 a 7 de `INICIO.md`.

**Versão de teste sem a configuração inicial: não começada**
- Ideia: ramo próprio, com a lista de `on_startup` vazia em `common/on_actions/00_on_actions.txt`. Falta ver os eventos chamados de dentro do history (`ferramentas/historia_eventos.py`) e listar o que some do mundo.

**Achado novo nos saves do desync, para retomar por aqui**
- Pessoas criadas são iguais nos dois PCs até a 999011176. A primeira diferente é a 999011177: no anfitrião é uma esposa para o barão 1879; no convidado esse barão segue solteiro e a esposa seguinte da fila ocupa o número.
- Os 9 maridos conferidos dessas esposas novas têm id com resto 3 na divisão por 28. Os outros 7 personagens conferidos, que receberam gente nova sem casamento, não têm. **Hipótese:** é a fatia diária da IA do jogo, que cria esposa para solteiro, e não um evento do mod.
- Falta: achar por que a IA casou 1879 só no anfitrião, conferir se algum script cria essas esposas e ver se isso vem antes dos eventos do dia. Se vier da IA do jogo, tirar a configuração inicial pode não resolver o desync.

### Retomado em 24/12/2026

- Levantamento terminado: `INICIO.md`, seção 8, e `classes_inicio.csv`.
- Pista do desync conferida: `DESYNC.md`, "Onde os sorteios se separam". A diferença começa antes da esposa do barão 1879.
- Versão de teste no ramo local `teste-sem-inicio`, sem tag, instalação nem push. Não juntar ao develop.
- Esperando: teste do save no dia 0 com a teste-13. Migração para o history: só com aprovação.
- Ruínas levadas para o history e marcadas como teste-14, só local. Dos 11 eventos dados como fixos, só esse cabia (`INICIO.md`, seção 8). Falta T43 e a escolha sobre os 24 sorteados.

## Eventos dos livros e da série (escolha do Arthur, 24/12/2026)

**Foco atual: só 8299 e 8300**, por decisão do Arthur. Levantamento e ordem em `EVENTOS-8299-8300.md`. As linhas 4, 7, 8 e 9 estão fora da fila por enquanto.

Ordem por impacto; o número de eventos é estimativa.

| # | Momento | Bookmark | Hoje | Eventos |
|---|---|---|---|---|
| 1 | Casamento Roxo, Tyrion e Tywin | 8299 | Escrito, sem teste em jogo (`CASAMENTO-ROXO.md`) | 21 |
| 2 | Norte contra os Bolton | 8299, 8300 | Escrito, sem teste em jogo (`NORTE-BOLTON.md`) | 17 |
| 3 | Motim contra o Jon | 8300 | Escrito, sem teste em jogo (`MOTIM-PATRULHA.md`) | 9 |
| 4 | Morte do Robert, prisão do Ned, começo dos Cinco Reis | 8284, 8289 | Nada encontrado | 18 |
| 5 | Cersei e o Alto Pardal | 8299, 8300 | Escrito, sem teste em jogo (`CERSEI-ALTO-PARDAL.md`) | 14 |
| 6 | Plano de Dorne | 8299, 8300 | Escrito, sem teste em jogo (`PLANO-DORNE.md`) | 10 |
| 7 | Dança: fim do Aegon II e regência | 8129 | `dance_of_dragons.1` a `.17` | 8 |
| 8 | Blackfyre: Capim Vermelho e Corvo de Sangue | 8195 | A guerra e a Companhia Dourada | 7 |
| 9 | Valdocaso e torneio de Harrenhal | 8259 | Só no history | 10 |

**Ressurreição no AGOT:** já existe, por R'hllor (`red_god_resurrect_effect`, `red_priest.38`, batalhas) e por um meistre (`battle_events`). A de R'hllor pede a religião dele, o traço de favorecido ou escolhido e magia forte, com 10% de chance de base; quem já voltou uma vez só precisa da religião. Jon começa nos Deuses Antigos, então não volta. Se ele se converte pelo evento que queima o bosque sagrado, recebe o traço de favorecido e passa a poder voltar. O motim tem uma tentativa própria da Melisandre, aprovada pelo Arthur.

**Idioma:** todo texto novo é só em inglês, repetido nas outras colunas.
