# De onde vem o crescimento (saves de 7940 a 7950, teste-7)

Fatos vêm da comparação entre saves; o que é hipótese está marcado.

## Adultos criados: 2.374 em 5 anos (475 por ano)

Contam só os que ainda estão no save de 7950. A data foi estimada pela ordem dos IDs.

| Grupo | Por ano |
|---|---|
| Sem função visível | 209 |
| Cônjuges de cortesãos e consortes de governantes (64 + 15) | 79 |
| Septões | 32 |
| Escravos | 32 |
| Comandantes | 25 |
| Meistres | 19 |
| Irmãs silenciosas | 13 |
| Conselheiros, castelões, médicos e capelães | 40 |
| Outros | 26 |

- 651 dos 2.374 já tinham morrido em 7950; cerca de 66 por ano morrem em até dois meses.
- 56 por ano entram em cortes de ruínas. Em 7950 havia 515 vivos nessas 41 cortes: 41 donos e 474 cortesãos. 411 dos 515 não têm função visível.
- **Ruínas, fato:** 192 dos 280 recém-chegados a elas são mulheres criadas com 16 a 23 anos, quase sempre uma de cada vez; 21 dos 41 donos estão casados, e a esposa entrou nos últimos 5 anos. Todo ano `unoccupied.201` separa o dono da esposa. **Conclusão provável:** o jogo cria outra esposa e a anterior fica na corte. São uns 38 dos 56 por ano. Os homens (18 por ano) vêm de outra fonte, não identificada.
- Conserto na teste-10 (ramo `ruinas-cortesaos`): a esposa sem família fica, e o dono de ruína não tem filhos. Quem já está na corte não é retirado. Sem teste em jogo.
- 104 por ano têm a marca `hist` no save; 371 não têm. **Hipótese:** com a marca são os `create_character` do mod (escravos, septões, meistres); sem ela, em maioria, o motor enchendo cortes, casando gente e nomeando comandantes. Não foi provado evento por evento.

**Cortes possíveis (nenhum aplicado)**

| Ideia | Ganho | Risco |
|---|---|---|
| Parar de separar os donos de ruínas todo ano (ramo `ruinas-cortesaos`) | até 38 por ano | Baixo; confirmar em observador que não nascem filhos |
| Septões: chamar só quando a corte não tem nenhum clérigo | parte dos 32 | Baixo; menos opções de capelão |
| Escravos criados por evento | parte dos 32 | Mexe no comércio de escravos |
| `COURT_PRUNE_SIZE` de 15 para 12 | desconhecido | O jogo tira gente das cortes por conta própria; pode sumir alguém útil |

## Mortos guardados: 27.243

Classificados pelo primeiro vínculo encontrado:

| O que os liga a algo | Mortos |
|---|---|
| Nada que eu tenha achado | 10.987 |
| Pai ou mãe de alguém vivo | 5.747 |
| Têm dinastia | 4.401 |
| Histórico de título | 2.307 |
| Pai ou mãe de outro morto | 1.736 |
| Citados por outro morto | 1.142 |
| Citados por um vivo | 629 |
| Linhagem | 202 |
| Artefato | 92 |

- O jogo apaga alguns: dos 22.753 mortos de 7940, 1.087 sumiram até 7950. Quem sumiu e quem ficou têm campos parecidos, e o critério é do motor.
- Artefatos e linhagens seguram poucos. Marcas do mod não aparecem como causa.
- Não conheço comando de script que apague um morto. O caminho é criar menos gente.

## Volantis

- **Fato:** nas três partidas `e_new_valyria` acabou no mesmo dia em que passou por eleição: 7899.1.10, 7915.10.28 (teste-2) e 7906.10.12 (teste-7). `k_volantis` acabou igual em 7928.4.24. São os únicos casos entre as eleições de reinos e impérios nos saves de 7900, 7920 e 7950.
- **Fato:** o history do AGOT mantém o império por eleição entre triarcas até 7996.12.16, quando fica vago. `k_volantis` segue com dono depois. Ou seja, a queda em 7906 não segue a história do mod.
- **Hipótese:** é erro na sucessão por eleição de triarcas, não escolha do AGOT. Não achei script que destrua o título nesse momento; pode ser o motor.
- **Fato:** nas quedas de 7899, 7906 e 7928, o eleito recebeu no mesmo dia outro reino por herança (Volantis nas duas primeiras, Lys na última). Em 7915 não recebeu. Nas outras cidades livres, que têm um reino só, o eleito fica com o título.
- **Hipótese mais forte:** ao herdar o outro reino, o eleito deixa de ser patrício do império, e o motor apaga o título. O caso de 7915 não prova nem nega. Em 23/12/2026 Arthur matou Marqelo pelo console em 7898, com a teste-7: no mesmo dia Vhalaso Botagonar recebeu o reino por herança e o império por eleição, o império ficou sem dono, e Vhalaso ficou com uma pretensão a ele. Os saves mostram o padrão, não a ordem interna do motor. `landed_titles`, leis, governo e eventos de morte e de sucessão não têm nada que destrua o título.
- **Conserto na teste-10 (ramo `volantis-eleicao`):** até dois dias depois da morte do triarca, se o título sumiu, ele volta ao eleito com a lei de eleição e os vassalos que ficaram soltos. Queda por guerra ou usurpação não é desfeita. Eventos de Valíria não mudam. Como testar: T36.
- **Opções:** (a) descobrir a causa e deixar o império durar, podendo cair por guerra; (b) recriar o título no eleito, no mesmo dia; (c) deixar como está. A (a) é a recomendada. Mexe no equilíbrio de Essos e fica perto dos eventos de Valíria, que não mudam.

## Guerras paradas (em develop, teste-9)

- Prazo: 5 anos sem combate, conferido uma vez por ano. Nos dois saves com histórico longo, só uma guerra voltou a ter batalha depois de 5 anos parada.
- Aplicando só o tipo de guerra e o prazo aos saves, acabariam duas em 7950: Qohor contra Lys e Tagganaro contra Tregyllo. Nenhuma em 7920, 7940 e 7945.
- Fica de fora, por ser contra o próprio suserano: a guerra contra Osgood do Vale, parada havia 11,7 anos em 7940.
- Ficam de fora também: toda guerra existente no primeiro ano da partida, invasão selvagem ao sul da Muralha e guerra de emancipação (Daenerys). A Dança e as rebeliões usam tipos de guerra que não estão na lista.
- Se o atacante ou o defensor principal morre, a contagem recomeça.

## Adultos sem função, 7905 a 7910 (teste-10)

De 2.433 adultos novos em cinco anos, 1.080 não têm função visível (216 por ano). 591 já morreram: 249 sem causa registrada, quase todos homens de 31 a 39 anos que duram cerca de um mês; 116 personagens temporários de evento, que morrem no mesmo dia; o resto de doença e saúde. Os 489 vivos estão espalhados por 272 cortes. Não há uma causa única e certa, então nada foi cortado.

## Sem função: escritos no history x criados no jogo

Adulto vivo, sem terra, cargo, comando ou papel religioso, e sem parente próximo, cônjuge ou amante que governe. "Com página" quer dizer que o personagem tem link da wiki em `00_WikipediaLinks.csv`; é a aproximação usada para canônico e deixa alguns de fora.

| Save | Vivos | Sem função | Do history, com página | Do history, parente próximo de um com página | Do history, outros | Criados no jogo |
|---|---|---|---|---|---|---|
| 7900 | 13.635 | 1.999 | 0 | 2 | 18 | 1.979 |
| 7910 | 16.056 | 2.228 | 0 | 0 | 35 | 2.193 |
| 8300 | 10.550 | 1.890 | 106 | 86 | 331 | 1.367 |
| 8305 | 12.018 | 1.803 | 90 | 87 | 282 | 1.344 |
| 8310 | 13.054 | 1.941 | 119 | 109 | 269 | 1.444 |

O history pesa mais em 8299 (cerca de 500 contra 20), mas o total sem função é parecido, e a maioria é criada durante o jogo.

Regra para qualquer limpeza: nunca atingir personagem do history dos livros ou da série, nem parente próximo deles. Na prática: só criados no jogo e sem parente próximo no history (1.112 em 8310).
