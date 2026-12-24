# Sistemas próprios do AGOT

Revisão de 22/12/2026, só por leitura do código. Nada foi testado em jogo e nada foi alterado.

**Como foi feita.** Um script percorreu os cerca de 3.600 eventos destes 21 sistemas e as decisões ligadas a eles. Ele procurou eventos que ninguém chama, opções sem efeito, custos escondidos, custos que não são exigidos e decisões que a IA não usa. Depois li por inteiro ou em boa parte as decisões de entrada e os eventos centrais. **Não li cada evento linha a linha.** O que está em "Hipótese" precisa ser visto em jogo.

**Notas:** Pronto = funciona de ponta a ponta pelo que li. Ajuste = funciona, mas tem defeito ou desequilíbrio claro. Inacabado = falta parte.

## Resumo

| Sistema | Nota | Eventos | Que rodam sozinhos | Principal ponto |
|---|---|---|---|---|
| Dragões e ovos | Pronto | 181 | 21 | O jogador não vê o que muda a chance |
| Duelos e julgamento por combate | Pronto | 157 | 0 | Nenhum defeito encontrado |
| Mega wars e guerra civil | Pronto | 253 | 10 | O mais complexo; precisa de teste longo |
| Trono de Ferro | Ajuste | 276 | 5 | Obras de Porto Real não exigem ter o dinheiro |
| Patrulha da Noite e selvagens | Ajuste | 130 | 16 | Berrante do Inverno dá 5.000 de prestígio |
| Outros e inverno | Pronto | 63 | 20 | Precisa de teste longo |
| Guarda Real | Pronto | 138 | 4 | Nenhum defeito encontrado |
| Meistres e Cidadela | Pronto | 71 | 7 | Nenhum defeito encontrado |
| Escravidão | Pronto | 140 | 4 | Vender escravo comum rende só 5 |
| Dothraki | Pronto | 75 | 6 | Nenhum defeito encontrado |
| Cidades Livres | Ajuste | 285 | 13 | Troca de partido com defeitos |
| Homens de ferro | Pronto | 147 | 5 | Nenhum defeito encontrado |
| Aço valiriano | Ajuste | 43 | 2 | IA não reforja; alquimia fabrica a espada |
| Wildfire | Ajuste | 113 | 3 | Elixir da imortalidade é fácil demais |
| Bastardos | Pronto | 122 | 1 | Nenhum defeito encontrado |
| Casas cadetes | Ajuste | 112 | 0 | A decisão do jogador só vale para homens |
| Torneios | Pronto | 228 | 5 | Marca de "em andamento" não vence sozinha |
| Colonização e ruínas | Ajuste | 153 | 31 | Harrenhal leva séculos para reconstruir |
| Sociedades | Ajuste | 820 | 1 | Uma loja de guerreiros ficou quase sem membros |
| Sacerdotes vermelhos | Pronto | 34 | 7 | Nenhum defeito encontrado |
| Troca-peles | Pronto | 58 | 15 | 11 eventos avaliam gente demais |

Nenhum sistema inteiro está inacabado.

## Um a um

### Dragões e ovos (pronto)
- **O que faz:** ovo, choco, doma, montaria, batalha, cerco, duelo entre dragões, fosso e morte.
- **Entrada:** decisões de chocar, domar, enfrentar, presentear ovo e chamar cavaleiros; mercador que vende ovo.
- **Fato:** chocar e domar são decididos por um peso com dezenas de fatores: sangue valiriano, regra do jogo, conhecimentos sobre dragões, traços. O texto não mostra nenhum deles. Quem perde na doma pode morrer.
- **Fato:** o sorteio é um evento enviado ao dono da Cidadela (`dragon.4`, `dragon.13`), que "escolhe" pela IA. Sem dono na Cidadela, o choco fica sem resposta.
- **Fato:** a IA não usa o botão de batalha, mas tem um evento próprio que faz o mesmo (`dragon.3199`). Não é defeito.
- **Hipótese:** se um jogador for dono da Cidadela, a escolha aparece para ele.
- **Peso:** 17 dos 21 eventos que rodam sozinhos não têm filtro largo (só governantes, religião etc.).

### Duelos e julgamento por combate (pronto)
- **O que faz:** duelo em rodadas, usado por outros 25 arquivos; julgamento por combate, dos sete e pela corte.
- **Entrada:** decisões do prisioneiro e do senhor; desafios.
- **Fato:** nada roda sozinho. A IA pede julgamento por combate e julga prisioneiros. Escolher campeão e pedir para vestir o negro são ações do jogador, com caminho separado para a IA.
- **Hipótese:** nenhuma pendente.

### Mega wars e guerra civil (pronto)
- **O que faz:** transforma a revolta de um rei em guerra do reino inteiro, com escolha de lado, independência e grande conselho. Inclui a Guerra dos Cinco Reis e a Rebelião de Robert.
- **Entrada:** início de guerra e decisão de escolher lado (só jogador; a IA escolhe por pulso anual, `mega_wars.21`).
- **Fato:** depende de muitas marcas em cada governante. Há eventos de limpeza para quando a guerra acaba.
- **Fato:** 25 eventos têm efeito que o texto não avisa. A maioria tira a marca interna de líder rebelde, sem consequência; os de história (Daenerys, Balon) incluem mortes.
- **Hipótese:** com dois líderes rebeldes ao mesmo tempo, alguma marca pode sobrar. Só um teste longo mostra.

### Trono de Ferro (ajuste)
- **O que faz:** fundação, coroação, obras de Porto Real, estradas, casa de verão, regência e pedidos de vassalos.
- **Fato (defeito):** ampliar a Fortaleza Vermelha, as muralhas e a frota custa 200 ou 250, mas a decisão não exige ter esse valor. A IA só reduz a vontade para 20% ou 10% quando não tem o dinheiro.
- **Fato:** a coroação custa 30 sem exigir. Dar título a si mesmo como regente custa 50 de prestígio sem exigir.
- **Fato:** a rede de estradas usa uma marca que nunca é apagada. É proposital: as obras seguintes vêm por evento.

### Patrulha da Noite e selvagens (ajuste)
- **O que faz:** recrutamento, desertores, patrulhas, castelos da Muralha, doações, rei além da Muralha, gigantes, roubo de esposa.
- **Fato (desequilíbrio):** o Berrante do Inverno sai em 1 de cada 3 buscas depois de vencer um cerco além da Muralha. Tocar dá 5.000 de prestígio; destruir dá 1.000. Tocar não tem custo nem risco para quem toca.
- **Fato:** no pedido de ajuda da Patrulha, a IA do sul quase sempre recusa. Seguidores dos deuses antigos e nortistas aceitam mais. Parece proposital.
- **Hipótese:** as duas decisões do berrante não dizem com que vontade a IA as usa. Pode ser que ela nunca use.

### Outros e inverno (pronto)
- **O que faz:** estações, fome, invasão dos Outros, mortos-vivos, pedidos de ajuda.
- **Fato:** na regra "canônica", a invasão só começa depois de 8290. Depois da derrota, só volta em 100 anos, ou 20 se foram apenas contidos em Westeros.
- **Fato:** o inverno não termina enquanto os Outros estiverem ativos.
- **Peso:** 20 eventos rodam sozinhos, 11 sem filtro largo; vários são de província.
- **Hipótese:** os efeitos do inverno em toda a Westeros podem pesar no mês em que muda a estação.

### Guarda Real (pronto)
- **O que faz:** sete membros, comandante, votos, brigas, parentes em guerra, Torre da Alegria.
- **Fato:** a IA preenche as vagas por evento; o botão de nomear é só do jogador.
- **Fato:** se faltar candidato, o sistema espera e tenta de novo depois de 100 dias.

### Meistres e Cidadela (pronto)
- **O que faz:** contratar meistre, mandar filho estudar, elos, conclave, grande meistre.
- **Fato:** se a Cidadela não tiver candidato, o jogo cria um. Não há beco.
- **Fato:** mandar um filho à Cidadela exige a regra que libera deserdar, e deserda o filho.

### Escravidão (pronto)
- **O que faz:** mercado, campos, imaculados, revoltas, abolição, fuga e compra da liberdade.
- **Fato:** vender um escravo sem nada de especial rende 5 e o tira do jogo. O texto avisa que a oferta é pequena.
- **Fato:** a decisão de abolir só aparece sem a DLC Conclave. Com ela, o caminho é a lei.
- **Fato:** entrar e sair do comércio de escravos é grátis e sem espera.

### Dothraki (pronto)
- **O que faz:** khalasar, companheiros de sangue, tributo ao Dosh Khaleen, bebês fracos, ataques.
- **Fato:** o tributo custa 250 e dá 200 de devoção e 100 de prestígio, a cada 3 anos. Equilibrado.
- **Fato:** se faltar quem governe o Dosh Khaleen, o jogo cria alguém.

### Cidades Livres (ajuste)
- **O que faz:** triarcas de Volantis, tigres e elefantes, eleições, bancos, senhores e facções locais.
- **Fato (defeito):** trocar de partido custa 250 de ouro e 200 de prestígio (400 para triarcas), sem exigir nem ter espera.
- **Fato (defeito):** ao trocar de tigre para elefante, a crônica não é registrada, porque o efeito para antes dela.
- **Fato (defeito):** um triarca vassalo do partido tigre lê que os **elefantes** ficarão zangados. Quem se zanga são os tigres.
- **Fato:** o evento `essos.161`, dos Antigos, não é chamado por ninguém.

### Homens de ferro (pronto)
- **O que faz:** saques, esposas de sal, assembleia (kingsmoot), Deus Afogado.
- **Fato:** o saque tem espera de 5 anos e prazo próprio para terminar.
- **Fato:** reconhecer um filho de sal custa até 150 de prestígio e 150 de devoção, sem exigir ter.

### Aço valiriano (ajuste)
- **O que faz:** herança, disputa, roubo, reforja, Gelo, Alvorada.
- **Fato (defeito menor):** ao escolher um ferreiro, o outro morre sem o texto avisar. É só limpeza de personagem criado, sem efeito para o jogador.
- **Fato:** só o jogador reforja espadas. A IA nunca.
- **Fato (desequilíbrio):** um alquimista com aprendizado 21 e traço de metalúrgico transforma ferro em espada de aço valiriano com cerca de 39% de chance, a cada 3 anos, por 50 de ouro e influência na guilda. Isso só vale com os dragões de volta ao mundo e para quem ainda não tem uma espada comum desse tipo.

### Wildfire (ajuste)
- **O que faz:** guilda, produção, uso em cerco, acidentes, poderes da sociedade.
- **Fato (desequilíbrio):** o elixir da imortalidade dá certo em 33% das vezes para um alquimista mediano e em 72% com aprendizado 27. Pode ser tentado a cada 3 anos. Exige o grau mais alto, ter descoberto a receita e os dragões de volta. Quem falha adoece e raramente morre.
- **Fato:** produzir fogo tem risco real de incêndio, e o texto avisa.

### Bastardos (pronto)
- **O que faz:** reconhecimento, legitimação, segredo de paternidade, primeira noite.
- **Fato:** legitimar custa 20 de devoção ou a boa vontade do septão. A IA usa.

### Casas cadetes (ajuste)
- **O que faz:** um bastardo adulto funda uma casa e promete-se a ele um título.
- **Fato:** esta decisão é só do jogador. Mas bastardos da IA também ganham casa própria, por evento, ao casar ou receber terra (`cadet.100` e `cadet.101`). O primeiro já aceita mulheres em casamento matrilinear.
- **Fato:** só vale para bastardos homens, mesmo onde mulheres herdam.
- **Fato (defeito):** custa 250 de prestígio sem exigir ter.
- **Fato:** quando acabam os nomes prontos de uma região, as casas se chamam "North", "South", "East" e "West".

### Torneios (pronto)
- **O que faz:** justa, tiro com arco, luta do Norte, feira de verão, apostas, rainha do amor e da beleza.
- **Fato:** a IA organiza e participa.
- **Fato, corrigido:** já havia uma trava que limpa as marcas se o torneio não terminar, mas a do tiro com arco nunca funcionava. E cancelar por guerra deixava a marca presa nos três tipos de torneio: o anfitrião deixava de receber convites. Os dois foram consertados.

### Colonização e ruínas (ajuste)
- **O que faz:** colônias em ruínas, crescimento por etapas, Harrenhal, Valíria.
- **Fato (defeito de ritmo), corrigido em relação à primeira versão deste texto:** Harrenhal são **três torres** de seis etapas cada, 18 no total. O ouro soma 5.750 (800 + 3 × 1.650). Cada etapa esperava em média 50 anos: perto de 590 anos com um senhor e um tesoureiro de administração 16.
- **Fato (defeito):** a IA tem dois caminhos. Um evento anual (`unoccupied.18`) já segue a regra de custo e só permite uma colônia por vez. A guerra de colonização exigia 900 de ouro fixos: demais na regra barata e menos que o preço nas regras normal (1.000) e cara (1.600).
- **Fato:** o preço cobrado é o mesmo pela decisão e pela guerra: 400, 1.000 ou 1.600 em ruínas, e metade disso em estepe.
- **Peso:** 31 eventos rodam sozinhos, a maioria só em províncias com ruína.

### Sociedades (ajuste)
- **O que faz:** guilda dos alquimistas, nove bancos, Cidadela, cinco cultos sombrios, quatro lojas de guerreiros.
- **Fato, corrigido:** a loja `warrior_lodge_bon` é do grupo cultural de Hyrkoon, que inclui a cultura da região de Yinishar. Quatro províncias ainda são desse grupo, então a loja pode aparecer, mas quase ninguém a usa.
- **Fato:** quatro eventos não são chamados por ninguém: `HF.12104`, `HF.25020`, `HF.50106` e `MNM.1852`.
- **Fato:** várias missões têm uma opção que a IA nunca escolhe, a de recusar. É proposital.
- **Hipótese:** as lojas dependem da DLC Holy Fury e os cultos, da Monks and Mystics. Sem elas, somem.

### Sacerdotes vermelhos (pronto)
- **O que faz:** conversão, cura, ressurreição, visões, Luminífera, sacrifícios.
- **Fato:** a cura gasta poder e tem espera de um ano. Ressuscitar tem 10% de chance de base, e a chance dobra para quem já voltou uma vez. Não achei limite de vezes.

### Troca-peles (pronto)
- **O que faz:** criança com sinais, vínculo com animais, voo, Filhos da Floresta e gigantes.
- **Fato:** cada animal aparece por evento com 65% de chance de vínculo. Com a chance falha, o evento tenta de novo.
- **Peso:** 11 eventos rodam sozinhos sem filtro largo. O gatilho já exige a marca de suspeito, mas o jogo precisa olhar todos os personagens para descobrir quem a tem. Disparar a partir de quem recebe a marca evitaria isso.

## O que se repete em vários sistemas

- **Cerca de 20 decisões cobram ouro, prestígio ou devoção sem exigir ter.** Em parte é estilo: perder prestígio como castigo é normal. O problema é o ouro, em seis delas: as três obras de Porto Real (200 a 250), a coroação (30), a troca de partido em Volantis (250) e contratar alquimista (15 a 50).
- **9 marcas são aplicadas sem efeito e nenhum código as consulta:** `desecrated_temple`, `expelled_from_citadel`, `grand_hunt_timer`, `held_nerge_timer`, `holding_summer_fair`, `laughing_timer`, `nomadic_rites`, `planning_duchy_adventure`, `throne_of_skulls`. Só aparecem como ícone. Pode ser proposital, como lembrete.

## Melhorias sugeridas, em ordem

| # | Melhoria | Valor para o jogador | Esforço |
|---|---|---|---|
| 1 | Harrenhal: reconstrução em cerca de 30 anos | Alto | Baixo |
| 2 | Corrigir a troca de partido em Volantis (texto, crônica, exigência, espera) | Médio | Baixo |
| 3 | Exigir o ouro nas obras de Porto Real, na coroação e nos outros casos | Médio | Baixo |
| 4 | IA colonizar conforme a regra de custo | Médio | Baixo |
| 5 | Imortalidade: chance menor, uma tentativa na vida ou risco maior | Alto | Baixo |
| 6 | Berrante do Inverno: menos prestígio e consequência para quem toca | Médio | Baixo |
| 7 | Mostrar na decisão de chocar e domar o que ajuda | Alto | Médio |
| 8 | Casas cadetes: permitir mulheres na decisão do jogador | Alto | Médio |
| 9 | Filtrar os eventos de troca-peles e outros que avaliam gente demais | Desempenho | Médio |
| 10 | Tirar a loja de Hyrkoon junto com as três províncias | Limpeza | Médio |
| 11 | Transmutação em aço valiriano mais rara | Médio | Baixo |
| 12 | IA reforjar espadas | Baixo | Médio |
| 13 | Prazo de segurança para as marcas de torneio | Médio | Baixo |
| 14 | Dar efeito ou tirar as 9 marcas vazias | Baixo | Baixo |

**Já aplicados** (aprovados por Arthur em 22/12/2026, um commit por item): 1 a 6 e o 8. As notas e os fatos acima descrevem o mod antes disso. Valores usados:

| Item | Valores |
|---|---|
| Harrenhal | 18 etapas e 5.750 de ouro, como antes. Cada etapa leva no mínimo 8 meses, mais 18 meses em média, e espera o senhor ter o ouro. Pela conta: cerca de 30 anos com senhor e tesoureiro de administração 16, 39 sem bônus, 55 na pior marca de atraso |
| Volantis | Exige 250 de ouro; aviso e crônica corrigidos |
| Porto Real e coroação | Exigem 250, 250, 200 e 30 de ouro |
| Colonização da IA | Reserva em ruínas: 450, 1.100 ou 1.750. Em estepe: 250, 550 ou 900. Uma colônia por vez |
| Elixir | Uma tentativa por vida |
| Berrante | 1.000 de prestígio; 55% nada, 30% ferimento, 10% mutilação, 5% morte |
| Casas cadetes | Mulheres solteiras ou em casamento matrilinear |

Limites da casa cadete de uma mulher: só os filhos de casamento matrilinear levam o nome novo, e filhos que ela já tinha ficam na casa em que nasceram. Num reino de sucessão só masculina, a herança pode sair da casa. Um noivado comum já marcado não é barrado.

## Segunda rodada das melhorias (22/12/2026)

**Aplicado, por ser erro certo:**
- **Torneios (item 13):** cancelar por guerra limpa a marca de torneio em andamento, e a trava do tiro com arco funciona.
- **Alquimista (resto do item 3):** contratar exige os 50, 30 ou 15 de ouro que já cobrava.
- **Limpeza (parte do item 14):** saem 4 marcas escondidas que nada lia e 6 eventos que ninguém chamava. O executável do jogo não cita nenhum deles.

**Aprovado pelo Arthur em 22/12/2026 e aplicado, um commit para cada:**

| O quê | Como ficou |
|---|---|
| Item 11: espada de aço valiriano por alquimista | 500 de ouro por tentativa (exigidos), 10% fixos, uma tentativa a cada 10 anos. Antes: 50 de ouro, de 8% a 39% conforme o alquimista, a cada 3 anos |
| Item 7: dragões | A descrição das decisões de chocar e domar lista o que ajuda. Nenhuma chance mudou |
| Casa cadete | Exige os 250 de prestígio que cobra |
| Item 9: animais dos troca-peles | Um sorteio por ano, cerca de 50% de aparecer um animal. Lugar, cultura e traços continuam pesando |
| Item 12: IA reforja espadas | A cada 10 anos, com 200 de ouro guardado (o preço é 100). A IA corre o mesmo risco de roubo do ferreiro que o jogador |
| Item 10: loja de guerreiros de Hyrkoon | Removida, com 2 decisões e 8 eventos só dela |
| Feira de verão | Volta a dar 0,05 de prestígio por mês. As outras quatro marcas ficam como lembrete |

## De onde vem o aço valiriano

Levantamento por leitura do código, sem mudar nada. Uma construção de castelo custa em geral de 50 a 500 de ouro, no máximo 800. Não achei limite de espadas no mundo: quase tudo só exige que a pessoa ainda não tenha uma.

| Fonte | Custo | Chance e frequência |
|---|---|---|
| Alquimista (novo) | 500 por tentativa, em média 5.000 por espada | 10%, a cada 10 anos |
| Mercador de Essos | 2.500, exigidos (antes 750) | Raro, só com a ambição de obter uma espada. Cerca de 25% de ser falsa, conforme o mercador; 50 a mais para examinar antes |
| Ferreiro em viagem | 2.500, exigidos (antes 600) | 1% (2% em um dos destinos) por visita |
| Forja com dragão | 1.500, exigidos (antes 400) | Certa, só antes da Perdição, com dragão, terra em Valíria e um sábio |
| Cofre em colônia de ruínas | Nada | Uma vez por província, cerca de 120 anos de espera. 80% de achar, 20% de morrer |
| Vitória em batalha | Nada | Peso de cerca de 1 em 1.000 por batalha, muda com o guerreiro |
| Saque e pirataria | Nada | 0,2% a 0,25% por sorteio |
| Navio antigo (homens de ferro) | Nada | 0,25% por navio achado |
| Mar Fumegante | Nada | 1% de achar; 95% de enfrentar um morto-vivo armado com uma |
| Covil de dragão morto ou domado e missões de companheiros | Nada | Dependem de vencer; em uma missão, 25% de recuperar a espada da casa |
| Reforjar | 100 | Só muda a aparência da espada que a pessoa já tem |
| Herança, confisco de preso, duelo | Nada | Só trocam a espada de dono |

**Preços novos, aplicados em 22/12/2026 com a aprovação do Arthur:** os três da tabela. O mercador só aparece para quem tem 2.500, e examinar a espada antes pede 2.550. Na forja, a armadura (mais 400) e a trompa (mais 200) exigem o ouro extra; antes a IA podia ficar devendo.

**Para ficar de olho:**
- Se a espada do mercador for falsa e ele fugir (até 50%), o comprador perde os 2.500.
- A IA ganha a ambição de ter uma espada com 500 de ouro, mas só compra com 2.500. Deve comprar bem menos.
- A armadura valiriana do ferreiro em viagem passou de 1.200 para 3.000, exigidos, sem a renda como alternativa. Decisão do projeto, ainda sem resposta do Arthur, em commit isolado.

# Terceira rodada: casamentos, mercenários, festas, epidemias, bancos e conselho

Eventos chamados: todos, menos 30076 a 30081 (vida de casado), que nada dispara.

## Corrigido

- 30042: ao punir o cortesão, a opinião dele não mudava.
- Petição em festa por filho cegado procurava uma opinião que não existe.
- Capangas do banco podiam tomar artefatos protegidos, porque a checagem usava a marca errada.
- Aviso do saque do banco citava o castelo de quem mandou, não o do devedor.
- 13 textos não apareciam por um espaço sobrando na chave; 5 dicas mostravam o nome interno.
- 21 erros de inglês.

## Escolhas aprovadas em 23/12/2026 e feitas na teste-12

Feitas todas as linhas, menos a da Regência (61130 e 61131), que não foi perguntada. A coluna "Hoje" mostra como era.

| O quê | Hoje | Sugestão |
|---|---|---|
| Contratar banqueiro | 50, 30 ou 15 moedas, sem exigir que tenha | exigir |
| Casamento luxuoso | 75, 40 ou 20 moedas, sem exigir | exigir |
| Comprar o artefato tomado pelo banco | custa 80 ou 40, exige só 40 ou 20 | exigir o preço inteiro |
| Divórcio pelo líder religioso | 150 de piedade, sem exigir | exigir |
| Tomar outra esposa | 100 de piedade, sem exigir | exigir |
| Favor de sabotar o trabalho | só tira 2 de cada atributo por 5 anos | ligar também a falha do trabalho, que o código já prevê e nunca ativa |
| Regência, 61130 e 61131 | duas opções com o mesmo efeito | diferenciar |
| Convite de cyvasse | uma vez na vida | repetir a cada 5 anos |
