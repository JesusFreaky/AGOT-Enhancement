# Sociedades novas: desenho (24/12/2026)

Pedido do Arthur: uma sociedade de cavaleiros, realista, e uma dos selvagens, mística.

## O que o AGOT 2.2 já tem

| Sociedade no jogo | Base do CK2 | Estado no save de 8310 |
|---|---|---|
| A Cidadela | herméticos | ativa, 373 membros (a maior) |
| Caminho Antigo (Ilhas de Ferro) | loja de guerreiros | ativa, 24 |
| Cavaleiros Dothraki | loja de guerreiros | ativa, 30 |
| Povo Livre (selvagens) | loja de guerreiros | ativa, 30. É de guerra, sem magia |
| Alquimistas | própria do AGOT | ativa, 20 |
| Banco de Ferro e banco de Qarth | própria do AGOT | ativas, 45 e 42 |
| Outros bancos (Rogare, Valíria e cinco livres) | própria do AGOT | não aparecem no save |
| Cinco cultos (Grande Outro, Estrelas, Deus da Tempestade, Os Frios, Estranho) | adoradores do demônio | não aparecem no save; dependem da regra de adoradores |

Não há sociedade de cavaleiros. Irmãos Pobres e Filhos do Guerreiro existem como companhias de soldados, e os Homens Sem Rosto como título.

## O que o CK2 permite
- Uma pessoa só pode estar em uma sociedade. Quem entra em uma nova deixa a Cidadela ou a loja.
- Quatro postos, cada um com vagas, bônus e poderes. Moeda própria, ganha por mês, que paga missões e poderes.
- O jogo cria os membros iniciais na primeira data. Por isso, campanha nova.
- Os poderes são decisões e eventos nossos. Não dá para criar tipo novo de janela, só trocar fundo, anel e símbolo.
- DLC: as lojas de guerreiros pedem Holy Fury; a Cidadela pede Mystics ao jogador. O mod conta com todas as DLCs.
- Custo: a ficha roda para cada membro a cada 2 anos, e a moeda todo mês. Hoje são perto de 560 membros. As duas sociedades abaixo somam até 332 se todas as vagas encherem.

## A sociedade do More Bloodlines (só referência)
É uma irmandade de troca-peles, aberta no mundo inteiro. Entra quem já tem o dom, sobe por moeda ligada ao animal, e o topo doma bichos exóticos. Dela fica só a ideia de um círculo de troca-peles; nada de texto, código ou arte.

Um limite nosso: em 8300, entre 10.550 vivos, só cerca de 20 têm animal ou visão verde. Uma sociedade só de troca-peles ficaria vazia. A nossa precisa de outra porta.

## 1. O Círculo do Represeiro (feito em develop, sem teste em jogo)

Nome no jogo: **The Weirwood Circle**. Uma só, porque só existe além da Muralha. Fica ao lado do Povo Livre: quem quer guerra vai para um, quem quer os deuses vai para o outro. Fonte única: `ferramentas/fontes/circulo.txt`; `python -B ferramentas/compila.py circulo` gera os nove arquivos do mod.

**Quem entra (teste-26).** Só quem segue os Deuses Antigos: povo livre, Norte e cranogmanos. A IA de fora do Norte só entra com o dom ou se for mística. O jogador entra com os Deuses Antigos ou com o dom. Selvagem entra mesmo sem terra, até duque. Outra fé e outros sacerdotes, não. Em 8300 há 119 candidatos do povo livre, 101 do Norte e 22 cranogmanos; dos 15 do começo, a conta dá 7, 7 e 1. Depois, a cada 2 anos, 65% dos convites vão para o povo livre e 35% para o Norte. Membro cortesão da IA pode ganhar a primeira pele: 6% para selvagem, 2% para os outros, a cada 2 anos. Conta: `ferramentas/mede_circulo.py`.

**Quem entra:** adulto do povo livre ou da fé de além da Muralha; seguidor dos deuses antigos, só com visão verde ou animal. Quem tem o dom entra direto; os outros passam pela noite na neve, que pode dar uma visão, doença ou nada. Ficam fora Guarda Real, Patrulha e meistres. A IA só entra com motivo e nenhum duque ou rei da IA entra sozinho.

| Posto | Vagas | Poder | Preço |
|---|---|---|---|
| Listener | 25 | ler as folhas: aviso sobre um conspirador, às vezes falso | acusar um inocente custa a opinião dele |
| Leaf Reader | 12 | tigela vermelha: cura; chamar um animal (corvo, javali, águia) | saúde menor por um ano; ferida |
| Skinchanger | 6 | lobo, gato-das-sombras, urso; vestir a pele do bicho; uma estação na árvore | a Fera cresce; meses de atributos baixos |
| Voice of the Trees | 3 | os grandes bichos; chamar a mata para a guerra; vidente verde; dar-se à árvore | ferida grave; o fim da vida comum |

**Criaturas.** Corvo 100%, javali 80%, águia 50% (montanha ou além da Muralha), lobo 85%, gato-das-sombras 65% (Norte, Muralha, Vale), urso-pardo 60%. Grandes bichos, só no último posto e só no Norte: grande alce 70%, lobo-gigante 50%, urso-das-neves 45%, mamute 30% (os dois últimos só além da Muralha). Falhar fere. Cada bicho serve para uma coisa ao vestir a pele: o corvo descobre tramas, a águia ajuda a guerra, o gato ajuda a tramar, o lobo caça, os de garra lutam, alce e mamute conhecem os caminhos. Sem dragões.

**Traços dos bichos.** Visíveis no retrato, no formato do AGOT ("um lobo sempre segue este personagem"), e fortes. Saiu a perda de 5 de opinião geral. O animal some se morre em duelo (todos) ou em batalha (lobo, lobo-gigante, gato e ursos), ou se é largado na escolha da Fera; herdeiro não recebe. Pelo Círculo, no máximo dois ao mesmo tempo. Nas crianças do AGOT que atraem vários, o limite caiu de seis para três. Vale para todo o jogo, inclusive os Stark.

| Bicho | Antes | Agora |
|---|---|---|
| Corvo | diplomacia 1 | diplomacia 2, intriga 3, erudição 1 |
| Javali | marcial 1 | marcial 2, combate 15, saúde 0,5 |
| Águia | marcial 4 | marcial 5, intriga 2, combate 5 |
| Lobo | marcial 2 | marcial 3, combate 15, saúde 0,5 |
| Gato-das-sombras | marcial 1 | intriga 4, marcial 1, combate 15 |
| Urso-pardo | marcial 3 | marcial 3, combate 25, saúde 1 |
| Grande alce | modificador, combate 5 | diplomacia 3, gestão 3, erudição 2, combate 10, saúde 1 |
| Lobo-gigante | marcial 3 | marcial 4, intriga 1, combate 30, saúde 1 |
| Urso-das-neves | marcial 3 | marcial 4, combate 35, saúde 1,5 |
| Mamute | modificador, combate 20 | marcial 5, gestão 1, combate 40, saúde 2 |

Para comparar: "strong" dá marcial 2, combate 20 e saúde 1. Ícone emprestado: alce (cavalo do CK2), mamute (elefante do AGOT), troca-peles (pata de urso), vidente verde (espiral) e um com a árvore (árvore).

**A escada do dom.** `ae_skinchanger` (troca-peles), `ae_greenseer` (vidente verde: posto 4 e visão verde, pela árvore) e `ae_treebound` (um com a árvore). O terceiro é o fim: vidente verde, 40 anos, ensinado por um filho da floresta ou com 60 anos, no máximo dois ao mesmo tempo. O jogador recebe dois avisos, com sete dias entre eles. Depois abdica para o herdeiro, não casa e não governa mais, e às vezes fala com o Círculo pelas folhas.

**A Fera.** Um contador escondido sobe a cada vez que se veste a pele. Avisos em 3 e 6. Em 9, a escolha: largar o dom e perder os animais, ou ficar com eles e perder parte de si.

**Linhagens.** Duas, só nascidas em jogo: Warg Blood (quem doma um grande bicho) e Green Blood (quem se dá à árvore). Filho adulto de quem tem o dom, ou do sangue, tem 12% de chance de visão verde; 24% com Green Blood.

**Filhos da Floresta.** Uma guia só narrada, rara, no extremo norte e do posto 3 para cima. Ensina, lembra a guerra antiga e como os Outros foram feitos, e pede sete árvores jovens em troca. Pode ir embora para sempre. Não cria personagem nem população. Na Longa Noite, quem a conhece recebe vidro de dragão.

**Missões:** achar um represeiro esquecido; ensinar um adulto da corte; queimar os mortos; paz entre dois clãs; caçar quem entrou na mente de uma pessoa, com a tentação de aprender.

**Bran e o corvo de três olhos.** Só citados numa visão, uma vez por campanha, se Bran está vivo. Bran e Jojen da IA nunca entram.

**O que ficou fora do More Bloodlines:** arte, textos, título do povo da floresta como governo, e bichos sem lugar além da Muralha (unicórnio, panda, leão, macaco, lagarto-leão e outros). A sociedade deles é aberta ao mundo inteiro; a nossa não. Mais detalhes em `MORE_BLOODLINES.md`.

**Falta ver no jogo:** se fundo, anel e ícones aparecem certos.

## 2. The Order of the Unbroken Oath (feita em develop, sem teste em jogo)

Uma ordem só, a pedido do Arthur, no lugar das seis regionais. Fonte: `ferramentas/fontes/cavaleiros.txt`; eventos `ko.*`. Exige campanha nova.

**Quem entra.** Cavaleiros e escudeiros feitos; mulheres de fé cavaleiresca com combate 40 ou mais, que passam por uma prova com resistência. Fora: Guarda Real, Patrulha, meistres. A IA entra só se é cavaleiro até duque, com menos de 60 anos e um traço que justifique; nunca covarde ou preguiçosa.

**Postos.** Sworn Sword (60 vagas), Knight-Errant (30), Banneret (12), Master of the Oath (5, para não travar com vários jogadores). No começo, 20, 10, 4 e 2. A moeda é Renown.

**Honra e perdição.** Contador escondido `ko_honour`, que começa em 10. Honra: 16 dá True Knight, 22 dá Knight of the Songs. Perdição: abaixo de 8 vem o primeiro sinal, abaixo de 5 Keeper of the Oath, abaixo de 2 a última porta: um ano consertando muros, ou The Oath and Nothing Else, sem volta. O jogador vê só frases ("Somebody will remember this", "This can be explained").

| Traço | Efeito |
|---|---|
| True Knight | marcial 1, diplomacia 1, opinião geral 5 |
| Knight of the Songs | marcial 3, diplomacia 3, combate 15, opinião geral 10, vassalos 5 |
| Keeper of the Oath | marcial 2, intriga 1, combate 5, suserano 10 |
| The Oath and Nothing Else | marcial 5, intriga 3, diplomacia -2, combate 25, opinião geral -10, suserano 15 |

**Esgrima.** Meio ano de treino por vez: seguro, com aço vivo (25% de ferida, 5% grave) ou pago a um mestre de Essos. Três lições boas sobem um grau do AGOT; de skilled para master só no posto 3 e com 35%. Rival da ordem no motor de duelos do AGOT, com espada cega e sem morte.

**Casos.** Cinco: a corda, as duas irmãs, a aldeia, o campeão e o cavaleiro ladrão. Um a cada 2 anos no máximo, com 500 dias de descanso. O da corda sorteia a verdade depois da escolha e cobra meses mais tarde.

**Torneios.** Os três níveis do AGOT. Vencer dá 75, 150 ou 300 de Renown. A ordem libera um torneio antes do prazo do AGOT, uma vez a cada dez anos, e ajuda com 25, 50 ou 100 de tesouro.

**Nomes.** Posto 3 indica. O manto branco passa a olhar primeiro quem foi indicado ou tem a ambição (`ko_white_first_trigger`, nos 16 pontos de `kingsguard.txt`), sempre com as exigências do AGOT; o rei pode recusar o nome. Guarda-costas: o senhor aceita ou não. Titulares e cadeias não mudam.

**Armas.** Uma peça a cada três anos, com meses de espera: espada simples 40 e malha 50 de ouro (posto 1), espada com nome 120 (posto 2), placas 180 (posto 3). Nada de aço valiriano. A espada da parede sai barata e tem história.

**Escudeiros.** Em cima do que o AGOT tem (`knight.2` a `.21`, `take_ward_squire`). Pajem de 7 a 10, escudeiro a partir de 11, no máximo dois por mestre nos pedidos da ordem.
- O jogador manda um filho a um de até três cavaleiros (senhor do reino, membro da ordem, alguém da própria corte). Aceito por outro governante, aliança de 5 anos.
- Um membro da ordem pode pedir um escudeiro: o pai decide.
- Laço escondido de 5, que sobe ou desce por eventos do lado do mestre, do escudeiro e do pai. Em guerra entre as casas, o mestre devolve, segura ou usa o refém.
- Na sagração do AGOT (`knight.20`) entram a vigília e os votos; o caminho do mestre passa em parte para o escudeiro; laço forte vira amizade, laço ruim vira rancor.
- Podrick, Edric Dayne e Egg começam com laço forte se estão com o mestre da história.
- Bran e a Sansa escondida não são pedidos. Menores não duelam e não morrem em evento nosso.

**Custo.** Um pulso por membro a cada 2 anos e um por criança por ano, que para na primeira linha se ela não é pajem nem escudeiro.

**Arte emprestada do CK2.** Fundo, anel e símbolo dos campeões olímpicos. Traços: escudo e espadas, espada dourada, elmo e crânio empalado.

**De onde veio a ideia.** O sistema de escudeiro do Orders of Chivalry (dentro do Mythological Enhancement) serviu de referência de etapas; nada foi copiado.

## Mais duas, só desenho

3. **O Templo Vermelho** (Essos, mística). Sacerdotes de R'hllor. Chamas que mostram verdade e engano, glamour, e a volta de um morto que custa a vida de quem beija. Símbolo da chama. O AGOT já tem muitos eventos de sacerdote vermelho para ligar.
4. **Os Pardais, fora dos planos** (24/12/2026: o Arthur achou complexo demais; não fazer sem pedido novo) (Sete Reinos, realista). A fé dos pobres: esmola, peregrinos, pressão contra senhor cruel. Encaixa na cadeia da Cersei e do Alto Pardal. Problema: seria uma só para sete reinos, o que o Arthur não quer; teria de ser dividida por região.

Os Homens Sem Rosto ficam de fora: a força deles é matar por encomenda, e isso esbarra na regra de mortes.
