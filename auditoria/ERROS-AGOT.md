# Erros do AGOT por leitura de lógica

Começado em 24/12/2026. Leitura do código, um sistema por vez. **Nada foi testado em jogo.**
Cada item foi conferido no fluxo inteiro (quem chama, o que grava, o que lê) e comparado com o AGOT original e o CK2 base.
Não repete `AUDITORIA.md`, `KNOWN_ISSUES.md`, `SISTEMAS.md`, `EVENTOS.md`, `EXERCITOS.md`, `PROXIMOS.md` nem `REVISAO-CADEIAS.md`.

**Gravidade:** Alta = quebra uma mecânica ou uma cadeia. Média = resultado errado que o jogador percebe. Baixa = raro, cosmético ou só da IA.
**Confiança:** Alta = o código não deixa dúvida. Média = depende de como o motor trata um caso. Baixa = hipótese, precisa de teste.
**Estado:** Corrigido (com o commit) ou Lista (espera a escolha do Arthur).

Caminhos a partir de `mod/AGOT Enhancement/`.

## Como foi feito

- Leitura compacta dos arquivos próprios do AGOT de cada sistema, com atenção a ROOT, FROM e PREV.
- Três varreduras por script, no mod inteiro, para achar candidatos; cada candidato foi lido antes de entrar na lista:
  1. escopo que se compara com ele mesmo (`ROOT = { ... who = ROOT }`): 26 candidatos;
  2. número prometido em tooltip que não aparece no efeito: 121 candidatos, quase todos falsos (ano contra dia, efeito no evento seguinte);
  3. motivos de guerra usados nos 27 saves guardados, para ver o que a IA de fato declara.
- O que é do CK2 base e o AGOT só herdou está marcado como "do jogo base".

## 1. Guerra e IA

Lido: `common/cb_types/AGOT_cb_types.txt` (os 20 motivos de guerra próprios, menos os de Valíria), o sistema de guerras paradas (`ae_guerra`), a escolha de lado da IA nas guerras civis (`mega_wars.7`) e a diferença dos defines de guerra para o jogo base. Não lido linha a linha: `00_cb_types.txt` (herdado do jogo base com ajustes) e o resto de `westeros_civil_war_events.txt` (25 mil linhas).

| # | Onde | Promete | Faz | Prova | Gravidade | Conserto | Confiança | Estado |
|---|---|---|---|---|---|---|---|---|
| G-01 | `common/cb_types/AGOT_cb_types.txt:2624` (`great_ranging`, `on_reverse_demand`) | A Patrulha, vencida numa Grande Patrulha, paga 4 anos de renda ao rei selvagem, como em todos os outros motivos de guerra | Paga a si mesma: nada sai do cofre | `ROOT = { prestige = -200 transfer_scaled_wealth = { to = ROOT value = 4.0 } }`. Os outros 14 `on_reverse_demand` do arquivo usam `to = FROM` | Baixa | Trocar por `to = FROM` | Alta | **Corrigido** (24/12/2026, sem teste em jogo) |
| G-02 | `events/plot_events.txt:5108, 5112, 5365, 5369` (8150 e 8151, tentativa de assassinato) | O golpe pode acontecer quando o alvo é convidado do banquete do conspirador, ou o conspirador é convidado do banquete do alvo (os comentários dizem isso) | As duas condições comparavam ROOT com ele mesmo. A primeira nunca valia; a segunda só valia para governante independente | `ROOT = { ... is_liege_of = ROOT }` e `ROOT = { ... liege = { character = ROOT } }` dentro de `plot_target_char` | Baixa | `is_liege_of = PREV` e `liege = { character = PREVPREV }` | Alta | **Corrigido** (53c91f2) |
| G-03 | `events/westeros_civil_war_events.txt:2107` (`mega_wars.7`, opção de apoiar o rei) | A IA apoia menos um rei louco | Todo senhor que não é louco apoia 20% menos, qualquer que seja o rei. A loucura do rei não entra na conta | `modifier = { factor = 0.8 FROM = { ROOT = { NOT = { trait = lunatic } } } }`: o teste entra em FROM e volta para ROOT | Baixa | `FROM = { trait = lunatic } NOT = { trait = lunatic }` | Média (a intenção é dedução minha) | **Corrigido** (24/12/2026, sem teste em jogo) |
| G-04 | `common/cb_types/AGOT_cb_types.txt:7250` (`enforce_justice`, `on_attacker_leader_death`) | Se quem cobra a justiça morre, o suserano é avisado (40035) e as marcas `enforce_justice_liege_1` a `_3` são apagadas | O bloco não entra em ROOT, como fazem `on_success` e `on_reverse_demand`. No escopo da guerra, testar marca de personagem não vale: nada é avisado nem apagado | Comparar as linhas 7213-7238 (dentro de `ROOT = { }`) com 7251-7269 (soltas) | Baixa | Envolver em `ROOT = { }` | Média (depende de qual é o escopo padrão desse bloco) | **Corrigido** (24/12/2026, sem teste em jogo) |

Conferido e sem erro:
- **Guerras paradas (`ae_guerra.1` a `.3`):** o prazo dá os 5 a 6 anos prometidos. Limite conhecido: as marcas ficam em opinião entre atacante e defensor; se um dos dois morre, o herdeiro recomeça a contagem.
- **`reclaim_ancestral_sword`** tem `can_use` vazio, o que parecia liberar a guerra para todos. Nos 27 saves nenhuma guerra usa esse motivo, então o jogo não o oferece; só o evento da espada roubada a declara.
- **Empréstimo entre senhores (38011 a 38016, `bankruptcy.103` a `.108`):** 75, 150, 300 e 500 voltam com 25%, como o texto diz.
- **Eleição de Volantis (`volantis.9` e `.10`):** os presentes pagos por voto são os do texto.
- **`trial.27`:** o texto promete +15 de tirania e a opção não tem o efeito, mas ele vem no evento seguinte (`trial.28` e `.29`).

Do jogo base, só anotado: `events/family_events.txt:3367` (37255) dá a opinião "pedido de casamento atendido" de FROM para o próprio FROM; nunca vale.

## 2. Economia

Lido: empréstimos (`decisions/new_loan_decisions.txt`, `bankruptcy.1`, 38001, 38011 a 38016, `bankruptcy.103` a `.108`), cofre de guerra (`decisions/ze_war_chest.txt`), imposto especial do Trono (`iron_throne.3` e `.4`), compra de escravo (`slavery.253`), revogação de freehold em Volantis e a varredura de custo contra exigência em todas as decisões. Não relido: o resto de `bankruptcy_events.txt` (já visto na terceira rodada de `SISTEMAS.md`), construções e leis de imposto.

| # | Onde | Promete | Faz | Prova | Gravidade | Conserto | Confiança | Estado |
|---|---|---|---|---|---|---|---|---|
| E-01 | `events/slave_trade_events.txt:4395, 4398` (`slavery.253`) | O senhor da IA que compra um escravo e o liberta perde 50 de prestígio, a não ser que seja libertador ou parente do escravo | O teste de parentesco comparava o comprador com ele mesmo. Quem tinha dinastia nunca perdia o prestígio; só comprador sem dinastia perdia | `ROOT = { ... NOR = { trait = liberator is_close_relative = ROOT AND = { NOT = { dynasty = 0 } dynasty = ROOT } } }` | Baixa | `PREV` no lugar de `ROOT` nas duas linhas | Alta | **Corrigido** (71f6d78). Só vale para a IA |
| E-02 | `decisions/new_loan_decisions.txt:279-294` e `events/bankruptcy_events.txt:2494-2509, 2541-2556` | Pedir empréstimo a um vassalo custa de 20 a 50 de prestígio, conforme o título | Custa duas vezes: uma ao pedir (decisão `take_loan_from_vassal`) e outra ao receber (38015 e 38016). Pela outra entrada (`request_loan`, escolhendo a pessoa) custa uma vez só | Os mesmos quatro `if` de prestígio nos dois lugares | Baixa | Tirar a cobrança da decisão, ou a do recebimento | Alta no fato, média na intenção | **Corrigido** (24/12/2026, sem teste em jogo) |
| E-03 | `events/bankruptcy_events.txt:157-181 e 543` (`bankruptcy.1`) | Em Difícil e Muito Difícil, a IA que toma empréstimo recebe 50% ou 100% a mais, de graça | O bônus é calculado antes de saber se algum banco empresta. Se nenhum empresta (dívida maior que o empréstimo possível), a IA não fica com o empréstimo mas recebe o bônus assim mesmo | O cálculo está na linha 157; o `break` da recusa, na 174; o pagamento `wealth = loan_ai_boost` no `after` (543) roda em qualquer opção | Baixa | Zerar `loan_ai_boost` antes do `break` | Alta | **Corrigido** (24/12/2026, sem teste em jogo) |
| E-04 | `decisions/volantis_decisions.txt:352-425` (`revoke_freehold`) | "Tomar todas as terras e bens" do freeholder preso | Quem revoga ganha sempre 75 de ouro. O preso perde de 0 a 100, conforme o que tem: com menos de 10 não perde nada, com 100 ou mais perde 100 | `FROM = { wealth = 75 }` fixo contra oito faixas de `wealth = -15` a `-100` | Baixa | Dar a quem revoga o mesmo valor que o preso perde | Alta | **Corrigido** (24/12/2026, sem teste em jogo) |
| E-05 | `events/iron_throne_events.txt:1666-1694` (`iron_throne.4`, imposto especial) | A carta do imposto tem sempre uma resposta | Um vassalo de título alto sem província em Westeros não cumpre a condição da opção de pagar nem a da opção de ficar isento. A carta chega sem botão | Opção A pede `any_demesne_province = { region = world_westeros }` e título alto; opção B pede título baixo | Baixa | Trocar a condição da opção B por "não cumpre a A" | Média (não sei se o jogo cria um botão padrão) | **Corrigido** (24/12/2026, sem teste em jogo) |

Conferido e sem erro: os juros dos três tipos de banco batem com o texto mostrado; o pagamento em parcelas da IA (`ai_repay_loan`) cobra principal e juros de cada parcela; a cobrança do castelão por obra pronta (950 e 20950) acha a baronia certa.

Observação para escolha, sem ser erro: `bankruptcy.1` dá à IA ouro extra por dificuldade (item E-03). O jogador não vê isso em lugar nenhum.

## 3. Conselho e cargos

Lido: guardiões (`common/minor_titles/wardens.txt`, `warden.1` e `warden.10`), castelão (`common/job_titles/job_castellan.txt`, 950 e 20950), ações dos conselheiros (`common/job_actions/AGOT_job_actions.txt`), a decisão que preenche o conselho (`decisions/councillor_decision.txt`), o voto de desconfiança (`councillor.60` a `.65`) e as decisões de regência (`decisions/regency_decisions.txt`, primeira metade). Não relido: os eventos de cada ação de conselheiro, já vistos em `SISTEMAS.md`.

| # | Onde | Promete | Faz | Prova | Gravidade | Conserto | Confiança | Estado |
|---|---|---|---|---|---|---|---|---|
| C-01 | `common/minor_titles/wardens.txt` (`lose_effect`) e `events/warden_events.txt:2540-2574` (`warden.10`) | Tirar o cargo de Guardião de alguém é definitivo, e custa a opinião de título revogado | Perder o cargo não apaga a marca `warden_of_the_north` (e leste, oeste, sul). Depois de qualquer guerra civil, `warden.10` devolve o cargo a todo vassalo que tem a marca e não tem o título, sem olhar se foi demitido nem se outro já ocupa o lugar | `warden.10` é chamado em `westeros_civil_war_events.txt:4363`; seu `limit` só pede a marca e `NOT = { has_minor_title }` | Baixa | Em `warden.10`, pular quem tem `opinion_revoked_honorary_title` do suserano e a região que já tem guardião | Média (não vi acontecer) | **Corrigido** (24/12/2026, sem teste em jogo) |
| C-02 | `decisions/councillor_decision.txt:374` | Sem castelão, a IA promove outro conselheiro a chanceler | A condição usava `job_castellan = { always = no }` para dizer "não há castelão". O jogo base usa a mesma forma em outro lugar, então pode ser que já valesse | Linha 374 antes da troca | Baixa | `NOT = { job_castellan = { always = yes } }`, que vale nos dois casos | Baixa (talvez não fosse erro) | **Trocado** (9a23718), sem mudar o resultado se a forma antiga já valia |

Conferido e sem erro: a contagem do voto de desconfiança (`councillor.60` a `.65`) bate com o placar mostrado; os eventos do castelão acham a baronia certa; as decisões de trocar o regente (duelo, pedido, ultimato) testam o regente e o suserano certos.

## 4. Herança e sucessão

Lido: as leis de sucessão (`common/laws/succession_laws.txt`, primeira metade), o herdeiro do Grande Conselho e a filha nomeada herdeira do começo ao fim (`dynasty.1`, `dynasty.936`, `.36`, `.38`, a limpeza na morte do herdeiro em `on_action_events.txt:12601` e na morte do senhor em `:15280`), as reivindicações tradicionais (`traditional_claims.1`, `.2`, `.198`, `.199`), a lista de eventos de `on_new_holder` e as decisões de criar reino (`decisions/kingship_decisions.txt`). Não lido: a eleição dos homens de ferro (`kingsmoot_events.txt`), as regras de voto (`AGOT_voting.txt`, 5,6 mil linhas) e `ze_introduce_heir.txt`, que vem do jogo base.

| # | Onde | Promete | Faz | Prova | Gravidade | Conserto | Confiança | Estado |
|---|---|---|---|---|---|---|---|---|
| S-01 | `events/dynasty_events.txt:5912` e `:5965-5979` (`dynasty.36` e `.38`) | Quando o herdeiro escolhido no Grande Conselho morre antes de herdar, ou herda, a lei do título volta a ser a de antes | Só volta se o título tinha lei cognática ou agnática, que são as duas marcas gravadas. Se o vencedor foi o parente mais velho, o título passa a senioridade; num título de lei cognática plena ou enática não há marca, e a senioridade fica para sempre | A marca `great_council_cognatic` ou `_agnatic` só é gravada em 5804-5821 para essas duas leis; `dynasty.38` só desfaz com a marca | Baixa | Gravar uma terceira marca para os outros casos e desfazer por ela | Média (caso raro; não vi acontecer) | **Corrigido** (24/12/2026, sem teste em jogo) |
| S-02 | `events/dynasty_events.txt:1281-1296` (`dynasty.1`, nomear a filha) | Guarda a lei antiga do título para devolver depois | O filtro só aceita título com lei cognática, então o teste seguinte de lei agnática nunca vale. Sem efeito hoje: nessa cultura a opção já é proibida para a IA | `limit = { ... has_law = cognatic_succession }` seguido de `if = { limit = { has_law = agnatic_succession } ...` | Baixa | Nenhum necessário | Alta | Só anotado |

Conferido e sem erro: as oito decisões de criar reino testam e destroem o título certo; a marca `has_great_council_heir` é apagada nos dois caminhos (morte do herdeiro e morte do senhor); `traditional_claims.198`, que roda em toda troca de dono, só olha título de duque para cima e sai cedo quando a regra está desligada.

## 5. Casamentos

Lido: os eventos de casamento (`500`, `500992`, `500995`, `500996`, `500998`, `500999`, `500997` em `events/on_action_events.txt:5801-8220`), a aliança de Mace Tyrell (`clash_of_kings.20` a `.22`) e a regra `ai_female_marriage_correction`. Não relido: banquete de casamento (`wedding.*`), já visto em `SISTEMAS.md`.

| # | Onde | Promete | Faz | Prova | Gravidade | Conserto | Confiança | Estado |
|---|---|---|---|---|---|---|---|---|
| M-01 | `events/on_action_events.txt:6202 e 6514` (`500996`, correção dos casamentos da IA) | A regra diz que a IA corrige casamentos ruins de governantes, herdeiras e parentes próximos (a opção 2 cita famílias de lei cognática plena ou enática) | A condição "é parente próximo" compara o governante com ele mesmo e nunca vale. A correção só acontece quando quem casa é o próprio governante ou o herdeiro. Filhos que não são herdeiros ficam com o casamento ruim | `is_close_relative = ROOT_FROM`, e nesse evento ROOT e FROM são o mesmo governante (chamada em 6040). O `immediate` do mesmo evento, linha 6098, usa `FROMFROM`, que é quem casa | Média | `FROMFROM` no lugar de `ROOT_FROM` nas duas linhas | Alta no fato. Vem do AGOT 2.2, igual | **Corrigido** (24/12/2026, sem teste em jogo) |

Conferido e sem erro: o dote (`500998`) dá o prestígio do texto por nível; `clash_of_kings.20` troca a esposa de Joffrey e tira Mace das guerras quando ele recusa a aliança, como o texto diz (visto acontecer nos dois saves da teste-13, um resultado em cada PC).

## 6. Outros (Caminhantes Brancos)

Lido: `common/cb_types/000_others_cb_types.txt` inteiro (`others_invasion` e `war_dawn`) e o nosso `common/cb_types/zzz_ae_norte.txt`. Não lido: os eventos `cold_winds.*`.

| # | Onde | Promete | Faz | Prova | Gravidade | Conserto | Confiança | Estado |
|---|---|---|---|---|---|---|---|---|
| O-01 | `common/cb_types/000_others_cb_types.txt:486` (`war_dawn`, `on_reverse_demand`) | Quem perde a Guerra pela Aurora entrega aos Outros o que eles ocuparam e o condado onde o exército deles está | O que foi ocupado vai para os Outros, certo. Mas o condado onde o líder dos Outros está é dado a quem **perdeu** (o atacante vivo). Se esse condado já é do perdedor, nada muda; se é de um terceiro, o perdedor ganha terra | `FROM = { ... location = { county = { usurp_title_plus_barony_if_unlanded = { target = ROOT type = invasion } } } }`. Em `war_dawn`, ROOT é quem declarou e FROM são os Outros. O bloco veio da linha 81 (`others_invasion`), onde os Outros são ROOT e `target = ROOT` está certo | Baixa | `target = FROM` | Alta | **Corrigido** (24/12/2026, sem teste em jogo) |

Conferido e sem erro: `cb_north_remembers` (nosso) não pode ser declarado à mão, limpa a marca do pretendente quando falha e chama o desfecho certo em cada resultado.

## 7. Dragões

Lido: `decisions/dragon_decisions.txt` inteiro (12 decisões). `events/dragon_events.txt` (21 mil linhas) já foi visto em `SISTEMAS.md` e não foi relido.

| # | Onde | Promete | Faz | Prova | Gravidade | Conserto | Confiança | Estado |
|---|---|---|---|---|---|---|---|---|
| D-01 | `decisions/dragon_decisions.txt:1017-1022` (`face_the_dragon_pi`) e `:457-461` (`face_dragon_dec`) | Quem fugiu de um dragão espera um ano para tentar de novo ("Has NOT ran from a dragon in the past year") | Pela decisão são 365 dias; pelo botão no retrato do dragão são 500 | `days = 365` contra `days = 500` para a mesma marca `ran_from_dragon` | Baixa | Igualar os dois em 365 | Alta | **Corrigido** (24/12/2026, sem teste em jogo) |

Conferido e sem erro: fogo em batalha e em cerco marcam prazos separados e os respeitam; dar ovo de dragão custa 200 de prestígio só fora da dinastia, como o texto mostra; as duas decisões de Daenerys escolhem o mesmo dragão que a condição testou.

## 8. Eventos novos do what if

Lido inteiro, pela lógica: Euron, Jovem Griff, Sansa no Vale, Coração de Pedra, Cersei, Dorne, Casamento Roxo, Norte e Motim, com os efeitos e condições de cada um. Do Casamento Vermelho li só as condições (a revisão anterior cobriu os eventos). Conferência cruzada por script nas dez cadeias: todo evento chamado existe, todo evento tem quem o chame, todo texto existe, todo alvo salvo é salvo antes de ser lido. **Nada foi testado em jogo.**

| # | Onde | Promete | Faz | Prova | Gravidade | Conserto | Confiança | Estado |
|---|---|---|---|---|---|---|---|---|
| W-01 | `events/crows_eye_events.txt:421` (`crows_eye.10`) | Em 8299, Euron eleito rei invade a Campina; 50 dias depois começa o ataque a Vilavelha | A guerra não era declarada. O comando estava dentro de `k_reach = { }`, que é título e não personagem, e sem o título que o motivo de guerra exige. Sem guerra, `crows_eye.11` falha na condição e todo o ataque a Vilavelha some em 8299. Em 8300 a guerra vem do history e a cadeia anda | `k_reach = { reverse_unsafe_war = { target = ROOT casus_belli = invasion_ironborn } }`. A guerra do Norte, da mesma leva, usa personagem e `thirdparty_title` (`north_remembers.17`); a guerra histórica de 8300 usa `landed_title=k_reach` | Alta | `holder_scope` e `thirdparty_title = k_reach` | Alta no erro; o conserto segue os dois modelos, mas só o jogo confirma | Corrigido, commit "Euron: a guerra contra a Campina…" |
| W-02 | `pw_throne_trigger`, `dp_throne_trigger`, `clash_of_kings.616`, `dornish_plan.4` e `.10`, `young_griff.13` e `.15`, `stoneheart.8` | As cadeias andam enquanto o Trono for da família de Joffrey | Testavam só `dynasty = 190`. Um jogador como Joffrey ou Tommen pode trocar o nome da casa para Baratheon (317) ou Baratheon-Lannister (1575) em `clash_of_kings.501`; os irmãos mudam junto. Aí o Casamento Roxo para no julgamento, Dorne não começa, Kevan nunca chega | Nos saves da teste-13 os três filhos têm `dnt=190`, com IA. `clash_of_kings_events.txt:252-270` troca a casa só para jogador. `rw_tywin_ready_trigger`, da primeira cadeia, já testava 190, 1575 e as duas marcas | Média (só com jogador no Trono que troque o nome) | Novo `ae_crown_family_trigger` com as quatro condições, usado nos oito lugares | Alta | Corrigido, commit "Cadeias: o teste da família do rei…" |
| W-03 | `events/crows_eye_events.txt:189` (`crows_eye.5`) | A assembleia sempre termina | O sorteio é entregue a quem era rei 25 dias antes. Se ele morre ou é preso nesse intervalo, o evento não dispara e a assembleia fica sem resultado; a marca `eu_moot` impede outra | `.1` agenda `.5` em ROOT; condição de `.5`: `has_landed_title = e_iron_isles prisoner = no` | Baixa | Entregar `.5` ao dono do título na hora (`e_iron_isles = { holder_scope = ... }`) por um evento intermediário | Média | **Corrigido**: um evento escondido em `e_rebels` entrega a decisão a quem governa no dia; rei preso pode perder a coroa |
| W-04 | `stoneheart.4` e `.7` | - | As marcas `ls_sworn` e `ls_spared` são gravadas e nunca lidas | conferência cruzada | Nenhuma | Apagar as duas linhas ou usá-las num texto | Alta | Só anotado |
| W-05 | `qt_blast_effect` (`common/scripted_effects/16_ae_rainha.txt:70`) | As mortes do Septo poupam jogadores (Margaery, Kevan, Mace e o chefe dos Filhos do Guerreiro só morrem se forem da IA) | O Alto Septão morre mesmo sendo jogador | a linha do Alto Septão não tem `ai = yes`; as outras quatro têm | Baixa (ninguém costuma jogar com ele) | Decidir se é de propósito | Alta no fato | **Corrigido** (24/12/2026, sem teste em jogo) |

Conferido e sem erro:
- `who = c_2107`, `imprison = c_2107` e `war_with = c_125009` (personagem pelo número do lado direito): o jogo base usa a mesma forma em `events/LT_featured_ruler.txt:24`.
- Mindinho e Yohn Royce têm o mesmo suserano em 8300 (`d_harrenhal` com `liege=k_vale` desde 8299.11.5), então o julgamento do Vale dispara.
- Em 8300, `young_griff.1` (agendado pelo bloco de 8299 do history) encontra `yg_landed` e para; não há desembarque duplo.
- Os alvos salvos (`pw_judge`, `pw_champion`, `jw_leader`, `nr_stark`) são passados só por eventos encadeados, que os carregam.
- A guerra do Norte limpa a marca do pretendente nos três desfechos.
