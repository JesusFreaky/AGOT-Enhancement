# Changelog

## Em develop

- Auditoria estática (AUDITORIA.md, listas em CSV e scripts).
- **Etapa 1, regiões.** Viram terra inacessível 129 províncias: Jogos Nhai, Yi Ti, Terras das Sombras, Leng, Moraq, Sothoryos com Naath, Ilhas Basilisco com Gogossos, Asabhad, Trader Town, Nefer, Thousand Islands, Jhogwin e The Great Sand Road. IDs e desenho do mapa não mudam.
  - Saem 1.500 personagens, os títulos da área, 10 companhias mercenárias, 3 guerras, 60 eventos, 3 decisões e a linhagem de Khiara. Culturas e religiões continuam definidas.
  - Locais sagrados novos: R'hllor em Myr; Sabedoria Estrelada em Lorath e Pyke; Deus de Muitas Faces em Lys; deuses das Bone Mountains em Matakur; Cantores da Lua em Norvos; corsários em Bloodstone e Velos; `pagan` e `ruin_rel` em Qohor; `aztec` em Volantis.
  - A rota do Extremo Oriente começa em Bayasabhad, Samyriana e Kayakayanaya.
  - Os Outros entram em Essos por Kayakayanaya, não mais pelos Five Forts.
  - Viagens: some o passeio pelo Mar de Jade; o do Mar do Verão e o da Pedra Negra têm paradas novas.
- **Etapa 2, history.** Exige campanha nova.
  - Saem 805 personagens antigos: quem não é antepassado próximo de alguém vivo em 7898, e as 72 pontes "Line of ..." que viviam séculos ou milênios. Ninguém perde irmão ou irmã com isso.
  - 1.088 títulos começam pelo dono de 7898 (4.264 mudanças antigas a menos). Dono, suserano, leis e nome são iguais aos de antes nas 22 datas. Reis novos podem ter outro número no nome, porque os antigos não contam mais.
  - Fundadores novos: Stark, Lannister, Arryn, Durrandon, Martell, Hoare, Gardener (Garth), Reyne e Mudd partem do membro mais antigo que ficou. Saem as linhagens históricas Greyiron, Justman e Teague; o começo alternativo ainda pode criá-las.
  - Personalizador de casas: 7 casas extintas não dão mais um pai antigo nem a linhagem dele.
  - Corrigidos 44 arquivos de títulos com fim de linha só CR. Em `b_freneroscastle` e `d_wolf_pack` um comentário engolia o resto do arquivo.
- **Etapa 3, erros.** Os erros da auditoria caem de 494 para 243 (já contando as etapas 1 e 2).
  - Títulos com dono morto: 23 corrigidos. O herdeiro assume na data da morte, ou o título fica vago (`b_dragon_gate`, `b_qohorwalls`, Brave Companions, Jolly Fellows, Stormbreakers e Wolf Pack).
  - Cenários: Dorne é jogada por Mara Martell em 8096 e por Qoren em 8106; Horn Hill, por Alan Tarly em 8129. Antes, os três apontavam para mortos.
  - 124 textos novos em inglês (`localisation/AGOT_Enhancement.csv`) e 5 textos que existiam sob a chave errada (torneio, julgamento, regência, pedido de título, Essos).
  - Avisos da consorte que foge montada em dragão voltam a chegar; o ID repetido `dragon.2399` foi separado.
  - Definidos `opinion_qolb_scandal` (-10, 12 meses), `opinion_squire_bribed` (+10, 3 meses), `opinion_refused_healing` (-10, 36 meses) e a marca `expelled_from_citadel`, sem efeito.
  - Tiradas chamadas a conteúdo que o AGOT não tem: `ambition.600`, visões da gravidez e dos herméticos, melhorias de maravilhas, coroas e fetiches do jogo base, rotas de comércio, plano `plot_dynasty_claim`, 4 execuções em fosso e o pedido do Alto Septão de depor um rival, que nunca começava a guerra.
  - As armas forjadas do evento HF.51008 agora são entregues.
- **Decisões de 22/12/2026.**
  - Gigantes: Wun Wun assume `d_giants` e `c_giants` quando Mag morre (8299.11.11). Por isso não aparece mais na corte de Tormund nem na de Jon Snow em 8300.
  - Marechal: ao receber a ordem de prender um dragão selvagem, pode recusar. Perde 100 de prestígio e o cargo, a opinião do senhor cai 15 por 3 anos, e o senhor é avisado (`dragon.2396`, texto novo). A IA recusa em cerca de 10% dos casos, mais se for covarde ou não gostar do senhor. A marca `capture_dragon` agora é apagada na derrota.
- Levantamento de eventos inúteis e pesados (`auditoria/EVENTOS.md`). Nada mudou no mod.
- **Etapa 4, segundo corte de regiões.** Substitui o que a etapa 1 dizia sobre Kayakayanaya, Samyriana e Bayasabhad.
  - Viram terra inacessível mais 9 províncias, a leste da linha pedida. Saem 40 títulos, entre eles o reino `k_hyrkoon`, e 174 personagens.
  - Yinishar (`d_adakhakileki`, 3 condados) passa a ser ducado de jure de `k_skahazadhan`. Donos e suseranos nas 22 datas não mudam.
  - A rota do Extremo Oriente começa em Yinishar e em Saaleq, com ramos para Vaes Dothrak, Meereen e Qarth.
  - Locais sagrados dos deuses das Bone Mountains: Adakhakileki, Yinishar, Western Stoneroad, Hubreq e Saaleq.
  - Os Outros entram em Essos por Yinishar. Os 6 lanceiros hyrkooni e o sumo sacerdote das Bone Mountains têm sede em Yinishar.
  - A costa de Qarth não foi cortada: a linha termina no canto dela.
- **Etapa 5, eventos.** Saem 136 eventos, 178 efeitos, 108 gatilhos e 2 decisões sem uso. 75 eventos ganham filtros que não mudam o resultado. Detalhes em `auditoria/EVENTOS.md`.
- Proposta para o desync do primeiro dia em `auditoria/DESYNC.md`, sem aplicar.
- CREDITS.md com a equipe do AGOT.
- **Etapa 6, erros que restavam.** A auditoria cai de 224 para 18, todos exceções conhecidas (AG-010).
  - 121 textos novos em inglês (`localisation/00_agot_enhancement.csv`): apelidos, culturas, dicas, decisões, preço dos Homens Sem Rosto, fuga da Guarda Real, julgamento por combate e outros. O mesmo texto vale para francês e espanhol.
  - 32 avisos de saúde, humor e assassinato apontam para o ID certo e voltam a chegar. O evento `bankruptcy.142`, tirado na etapa 5, volta: a única chamada tinha um erro de digitação.
  - Saem 20 chamadas a eventos que nunca existiram.
  - Imagens erradas ou ausentes corrigidas, inclusive a compleição dos retratos dorneses.
  - Triagem dos avisos do Validator em `auditoria/validator/CONFERENCIA.md`: cerca de 100 trechos corrigidos.
- **Tamanho.** O mod cai de 1.049,8 para 918,9 MB (em .zip, de 391,9 para 353,4). Saem 419 imagens sem uso; 1.190 são compactadas sem perda e 75 com teste de qualidade. Detalhes em `auditoria/tamanho/TAMANHO.md`.
- **Quatro escolhas aprovadas:** bancos falidos são dissolvidos; os condados de Griffin's Roost voltam ao duque; a Espada dos Deuses funda uma linhagem; o dono endividado facilita o contrabando na província dele.
- **Correções pequenas:** noivado na escolha da IA, exército de Balon na capital dele, oficina de alquimistas procurada na província, regência no contrabando.
- **Volantis, Porto Real e coroação:** exigem o ouro que cobram; aviso e crônica da troca de partido corrigidos.
- **Harrenhal** em cerca de 30 anos com gente capaz, com o mesmo ouro (5.750) e as mesmas 18 etapas. Cada etapa espera o senhor ter o ouro.
- **Colonização pela IA:** a reserva segue a regra de custo, uma colônia por vez.
- **Elixir da imortalidade:** uma tentativa por vida.
- **Berrante do Inverno:** 1.000 de prestígio, com risco de ferimento (30%), mutilação (10%) e morte (5%).
- **Casas cadetes:** mulheres solteiras ou em casamento matrilinear também podem fundar.
- **Tamanho, segunda rodada:** de 919 para 885,6 MB, com 1.120 imagens regravadas sem mudar nenhum ponto. Nas telas de carregamento saem só as cópias reduzidas.
- **Eventos espaçados:** 76 eventos deixam de ser testados a cada 20 ou 50 dias e passam para pulsos de 1, 2 ou 5 anos, com a mesma frequência média. Ver `auditoria/ESPACADOS.md`.
- **Torneios:** cancelar por guerra não prende mais o anfitrião; a trava do tiro com arco funciona. **Alquimista:** contratar exige o ouro.
- **Limpeza:** 6 eventos sem chamada e 4 marcas escondidas sem uso.
- **Espada de aço valiriano por alquimista:** 500 de ouro por tentativa, 10% de chance, uma vez a cada 10 anos.
- **Dragões:** as decisões de chocar e domar mostram o que ajuda. **Casa cadete:** exige os 250 de prestígio. **Feira de verão:** volta a dar prestígio.
- **Troca-peles:** um sorteio por ano no lugar de 11 eventos testados o tempo todo. **IA** pode reforjar espadas a cada 10 anos, com 200 de ouro guardado.
- **Loja de guerreiros de Hyrkoon** removida.
- **Preço do aço valiriano:** mercador e ferreiro em viagem 2.500, forja com dragão 1.500, sempre exigindo o ouro.
- **Início:** sai o aviso de checksum do dia 1 e a regra de jogo dele; era só texto.

## 0.1.0 (22/12/2026)

- Base: cópia byte a byte do AGOT 2.2, com manifesto SHA-256 e descritor externo. Nenhuma mudança no mod.
