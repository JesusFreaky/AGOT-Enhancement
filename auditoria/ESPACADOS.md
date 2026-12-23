# Eventos espaçados

Leitura um por um dos 111 eventos marcados "trocar de frequência" em `EVENTOS.md` (o texto de lá diz 110; a tabela tem 111), em 22/12/2026. Nada foi testado em jogo.

## Resumo

- **76 foram para um pulso** e **35 ficaram como estavam**.
- A frequência média é a mesma, já contando o que apressa ou atrasa cada evento.
- Os números são estimativa por leitura de código, não medição de velocidade.

| Condições testadas por ano | Antes | Depois |
|---|---|---|
| Eventos que rodam sozinhos | 48,2 milhões | **34,6 milhões** (−28%) |
| Pulso anual | 17,4 milhões | 18,1 milhões (+4%) |
| Pulso de 2 anos | 1,5 milhão | 1,8 milhão |
| Pulso de 5 anos | 2,46 milhões | 2,48 milhões |
| **Tudo somado** | 71,5 milhões | **59,1 milhões** (−17%) |

Só os 76 movidos: de 13,5 para 1,1 milhão.

## O que muda para o jogador

- A pessoa só pode receber o evento no dia do pulso dela, não em qualquer dia.
- Um evento que se repete ocorre no máximo uma vez por pulso.
- Textos, opções e efeitos não mudaram.
- Quem morre ou muda de situação entre dois pulsos pode não receber o evento. Na média isso se compensa.

## Como a chance foi calculada

- Leitura usada: o jogo dá 50% de chance de o evento ocorrer dentro do "tempo médio". É a interpretação usual, não confirmada em jogo.
- Chance por pulso = 1 − 2^(−meses do pulso ÷ tempo médio).
- Cada evento sorteia em lista própria, então um não tira a vez do outro.
- Os modificadores viraram pesos ajustados. A chance básica é exata. Quando vários aceleradores se somam em uma pessoa, a conta aproxima: a diferença média ficou abaixo de 1,5 ponto em quase todos. As exceções são `fire_obsessed.1` (5,4) e `friends_rivals.206` (2,7). Em combinações raras chega a 18 pontos.
- Três eventos (`WoL.1160`, `64080` e `69039`) ganharam o filtro "tem amante" antes da busca pelos amantes. O resultado é o mesmo.

## Movidos

"Chance" é a básica, por pulso, sem modificadores. O peso é em milhares de condições por ano.

### Religião e magia

| Evento | O que faz | Antes: tempo médio | Depois | Chance | Peso |
|---|---|---|---|---|---|
| `religious.2` | Cortesão pede carreira religiosa | 208,3 anos | A cada 2 anos | 0,66% | 1.394 → 78 |
| `religious.201` | Alto Septão cobra penitência de um pecador | 60 anos | A cada 2 anos | 2,3% | 983 → 55 |
| `religious.4` | Cortesão de um templo vira sacerdote | 8,3 anos | Anual | 8,0% | 113 → 13 |
| `SoA.4030` | Cortesão tenta converter colega à fé do senhor | 10 anos | Anual | 6,7% | 546 → 61 |
| `SoA.3000` | Nasce uma criança demoníaca | 5000 anos | A cada 5 anos | 0,07% | 192 → 4 |
| `cold_winds.10` | Selvagem cruel adere aos Outros | 100 anos | A cada 2 anos | 1,4% | 556 → 31 |
| `essos.184` | Devoto recebe a bênção do Roine | 33,3 anos | Anual | 2,1% | 349 → 39 |
| `essos.9` | Chega um feiticeiro das sombras à corte | 600 anos | A cada 5 anos | 0,58% | 239 → 5 |
| `warlock.0` | Chega um bruxo de Qarth à corte | 600 anos | A cada 5 anos | 0,58% | 232 → 5 |
| `red_priest.1` | Chega um sacerdote vermelho à corte | 350 anos | Anual | 0,20% | 230 → 26 |
| `ironborn_events.10` | Homem de ferro quase se afoga e vira devoto | 400 anos | A cada 2 anos | 0,35% | 69 → 4 |
| `high_valyrian.15` | Valiriano louco bebe wildfire | 750 anos | A cada 5 anos | 0,46% | 182 → 4 |
| `high_valyrian.20` | Convite à antiga fé valiriana | 800 anos | A cada 5 anos | 0,43% | 63 → 1 |
| `RIP.21000` | Medo da morte, início da busca pela vida eterna | 1000 anos | A cada 5 anos | 0,35% | 110 → 2 |
| `635099` | Loucura ligada aos Antigos | 1500 anos | A cada 5 anos | 0,23% | 34 → 1 |
| `TOG.3250` | Exorcismo de criança demoníaca | 56,7 anos | A cada 2 anos | 2,4% | 41 → 2 |

### Amores, casamento e família

| Evento | O que faz | Antes: tempo médio | Depois | Chance | Peso |
|---|---|---|---|---|---|
| `WoL.1160` | Amante sofre com um mau casamento | 12 anos | Anual | 5,6% | 42 → 5 |
| `WoL.1150` | Cansaço de ter vários amantes | 6,7 anos | Anual | 9,9% | 893 → 99 |
| `WoL.1000` | Cônjuge descobre a traição | 30 anos | Anual | 2,3% | 315 → 35 |
| `WoL.1100` | Amante perde o interesse | 10 anos | Anual | 6,7% | 42 → 5 |
| `64200` | Casados se tornam amantes | 50 anos | Anual | 1,4% | 241 → 27 |
| `64080` | Esposa se retira para o septo por causa do caso | 10 anos | Anual | 6,7% | 12 → 1 |
| `190046` | Filho quer casar com uma plebeia | 1000 anos | A cada 2 anos | 0,14% | 171 → 10 |
| `69039` | Cônjuge furioso cobra o fim do caso | 5 anos | Anual | 12,9% | 13 → 1 |
| `69038` | Filhos ficam decepcionados com a traição | 5 anos | Anual | 12,9% | 50 → 6 |
| `69064` | Filho pergunta da falta de fé do pai | 5 anos | Anual | 12,9% | 50 → 6 |
| `89015` | Primeira esposa quer o filho como herdeiro | 26,7 anos | Anual | 2,6% | 23 → 3 |
| `89020` | Esposa trama contra o herdeiro | 35 anos | Anual | 2,0% | 31 → 3 |
| `89030` | Esposa trama contra outro filho | 68,3 anos | Anual | 1,0% | 25 → 3 |
| `widowed.5` | Fim do luto | 10 anos | Anual | 6,7% | 50 → 6 |
| `REP.160` | Romance entre famílias rivais (rapaz) | 8,3 anos | Anual | 8,0% | 24 → 3 |
| `REP.162` | Romance entre famílias rivais (moça) | 8,3 anos | Anual | 8,0% | 22 → 3 |

### Infância e tutores

| Evento | O que faz | Antes: tempo médio | Depois | Chance | Peso |
|---|---|---|---|---|---|
| `friends_rivals.200` | Criança faz amizade na corte | 6,7 anos | Anual | 9,9% | 81 → 9 |
| `friends_rivals.202` | Criança se aproxima de uma tímida | 6,7 anos | Anual | 9,9% | 25 → 3 |
| `friends_rivals.204` | Colega defende a criança do tutor | 6,7 anos | Anual | 9,9% | 21 → 2 |
| `friends_rivals.206` | Rapaz ajuda um colega tímido com as moças | 6,7 anos | Anual | 9,9% | 30 → 3 |
| `friends_rivals.208` | Rapaz tímido pede ajuda com as moças | 6,7 anos | Anual | 9,9% | 40 → 4 |
| `friends_rivals.216` | Jovem perde para outro mais forte | 6,7 anos | Anual | 9,9% | 72 → 8 |
| `friends_rivals.218` | Criança sofre com um valentão | 13,3 anos | Anual | 5,1% | 122 → 14 |
| `friends_rivals.220` | Jovem cruel arruma um rival | 6,7 anos | Anual | 9,9% | 21 → 2 |
| `friends_rivals.226` | Alguém rouba a boneca da menina | 13,3 anos | Anual | 5,1% | 41 → 5 |
| `friends_rivals.228` | Vassalo quer aprender com um conselheiro e tomar o cargo | 6,7 anos | Anual | 9,9% | 57 → 6 |
| `2480` | Vassalo se oferece como tutor | 20 anos | Anual | 3,4% | 279 → 31 |

### Corte e cargos

| Evento | O que faz | Antes: tempo médio | Depois | Chance | Peso |
|---|---|---|---|---|---|
| `75000` | Chanceler brilhante dá bônus | 30 anos | A cada 2 anos | 4,5% | 39 → 2 |
| `75001` | Marechal brilhante dá bônus | 30 anos | A cada 2 anos | 4,5% | 39 → 2 |
| `75002` | Tesoureiro brilhante dá bônus | 30 anos | A cada 2 anos | 4,5% | 90 → 5 |
| `75003` | Mestre dos sussurros brilhante dá bônus | 30 anos | A cada 2 anos | 4,5% | 29 → 2 |
| `105075` | Músico da corte faz uma canção | 20,8 anos | Anual | 3,3% | 77 → 9 |
| `105100` | Poeta da corte faz versos | 20,8 anos | Anual | 3,3% | 77 → 9 |
| `105150` | Copeiro tenta envenenar o senhor | 20,8 anos | Anual | 3,3% | 77 → 9 |
| `105200` | Arquiteto propõe uma obra | 20,8 anos | Anual | 3,3% | 77 → 9 |
| `105250` | Provador tenta envenenar o senhor | 20,8 anos | Anual | 3,3% | 77 → 9 |
| `73560` | Cortesão espera recompensa por serviços | 6,2 anos | Anual | 10,5% | 190 → 21 |
| `maester.3` | Jovem quer ir para a Cidadela | 23,3 anos | Anual | 2,9% | 353 → 39 |
| `court.50` | Casa sem terra pede abrigo a um rei | 50 anos | A cada 2 anos | 2,7% | 26 → 1 |
| `50010` | Senhor cruel quer torturar um preso | 20 anos | Anual | 3,4% | 85 → 9 |
| `slavery.1100` | Um escravo se destaca | 20 anos | Anual | 3,4% | 84 → 9 |
| `TOG.168` | Urso de estimação ataca um cortesão | 56,7 anos | A cada 2 anos | 2,4% | 113 → 6 |

### Regiões, Muralha, Volantis e dragões

| Evento | O que faz | Antes: tempo médio | Depois | Chance | Peso |
|---|---|---|---|---|---|
| `mountain_clans.17` | Clã das montanhas rapta alguém no Vale | 50 anos | A cada 2 anos | 2,7% | 1.909 → 106 |
| `words_events.1` | Encontro com guerreiros dos clãs no Vale (Arryn) | 50 anos | A cada 2 anos | 2,7% | 190 → 11 |
| `words_events.5` | Colheita na Campina (Tyrell) | 30 anos | A cada 2 anos | 4,5% | 154 → 9 |
| `words_events.8` | Novo veio de ouro nas Terras Ocidentais | 50 anos | A cada 2 anos | 2,7% | 24 → 1 |
| `nightswatch.14` | Patrulheiro pensa em desertar | 300 anos | A cada 2 anos | 0,46% | 51 → 3 |
| `nightswatch.25` | Primeiro patrulheiro volta ferido | 150 anos | A cada 5 anos | 2,3% | 29 → 1 |
| `nightswatch.92` | Recruta violento na Patrulha | 200 anos | A cada 5 anos | 1,7% | 29 → 1 |
| `nightswatch.97` | Desertor volta e pede perdão | 150 anos | A cada 5 anos | 2,3% | 29 → 1 |
| `nightswatch.98` | Patrulheiro desaparece | 150 anos | A cada 5 anos | 2,3% | 29 → 1 |
| `volantis.118` | Triarca elefante investe na cidade | 20 anos | A cada 2 anos | 6,7% | 50 → 3 |
| `volantis.120` | Triarca tigre investe na cidade | 20 anos | A cada 2 anos | 6,7% | 50 → 3 |
| `skinchanger.15` | Suspeito de ser troca-peles nas terras do senhor | 75 anos | A cada 2 anos | 1,8% | 44 → 2 |
| `55010` | Governante adota a cultura local | 50 anos | Anual | 1,4% | 642 → 71 |
| `fire_obsessed.1` | Alguém fica obcecado por fogo | 900 anos | Anual | 0,08% | 551 → 61 |
| `250281` | Oferta de espada de aço valiriano | 7500,1 anos | A cada 2 anos | 0,02% | 39 → 2 |
| `dragon.2696` | Encontro com um dragão selvagem | 10 anos | Anual | 6,7% | 50 → 6 |
| `dragon.1099` | Dragoa põe um ovo | 80 anos | A cada 2 anos | 1,7% | 49 → 3 |
| `dragon.66` | Dono de ovo aprende sobre ovos | 8 anos | Anual | 8,3% | 48 → 5 |

## Ficaram como estavam

| Evento | O que faz | Por quê |
|---|---|---|
| `wildfire.21` | Queimado em um incêndio | O incêndio é passageiro: só a data do pulso contaria |
| `skinchanger.6 a .14, .37 e .38 (11)` | Criança ganha um animal | Ficou fora desta rodada. Depois, com a aprovação do Arthur, virou um sorteio único por ano, para não vir mais de um no mesmo dia |
| `Plus.151` | Tentativa de sequestro | Depende de o alvo estar no mesmo lugar; o plano ficaria parado até a data do pulso |
| `CM.6200`, `CM.6201` | Suspeita de plano de assassinato | Reação a um plano em andamento |
| `91399`, `91499`, `91099`, `job_chancellor.1`, `job_chancellor.4` | Resultado das missões do chanceler | Com data fixa, bastaria pôr o chanceler na missão perto do dia |
| `better_rebels.15` | Marechal acalma uma revolta | Resposta rápida a um problema em curso |
| `64055` | Pai descobre o namoro do filho | Tempo médio de 1 ano; perderia o momento |
| `64085` | Amantes querem casar | A gravidez apressa o evento em até 5 vezes |
| `6081` | Ferida cicatriza | Tempo médio de 20 meses |
| `6467` | Filho com escamagris | Urgente: tempo médio de 2 anos |
| `38020`, `38069` | Endividado toma bens do templo ou vende terras | Reação à dívida |
| `63030` | Vassalo cobra pelas tropas | Fica mais provável a cada mês de guerra |
| `69074`, `69076` | Provar coragem | A chance dura só 5 anos |
| `feast_for_crows.6` | Davos e o filho dos Stark | História ligada à data |
| `free_cities.202` | Sacrifício ao Bode Negro | Perdendo uma guerra, o tempo cai de 100 anos para 6 meses |
| `dragon.1199` | Morte de dragão | Dragão doente morre em cerca de 2 meses |
| `slavery.606` | Fuga de escravo com dragão | Tempo médio de 3 anos |
| `TOG.3203` | Gravidez demoníaca | Só vale durante a gravidez |

## O que ainda pesa

Fora desta lista, os que rodam sozinhos e mais pesam são `73557`, `raid_events.98`, `faceless.10`, `nightswatch.1`, `mountain_clans.14` e `mountain_clans.1`. Somam cerca de 9 milhões e estavam marcados "manter". São o próximo lugar para procurar ganho.

Para refazer: `python ferramentas/espacados_peso.py`. A lista de pulsos fica em `common/on_actions/01_agot_enhancement_pulses.txt`.
