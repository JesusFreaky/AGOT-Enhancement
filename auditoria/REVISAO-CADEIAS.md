# Revisão das seis cadeias juntas

24/12/2026: Casamento Vermelho, Casamento Roxo, Norte, Motim da Patrulha, Cersei e Dorne. Leitura dos arquivos e simulação, **sem teste em jogo**.

## O que mudou

- **Jon volta com certeza** se Melisandre estiver na Muralha (decisão do Arthur). Ele fica 4 dias fora de ação, com o estado de viagem do AGOT, e continua comandante. Se ela não estiver lá na hora do rito, ele morre de fato.
- **Cersei:** se Myrcella tomasse o Trono, a cadeia começava com textos que falam em filho e rei. Agora pede um rei homem.
- **Norte:** Robb pode terminar o Casamento Vermelho preso, e o texto de Porto Branco falava no assassino dele. Trocado por "the man who sold Robb".
- **Inglês:** "can not" corrigido em dois textos antigos do Casamento Vermelho.

## Contradições procuradas

| Caso | Resultado |
|---|---|
| Tywin morto, mas citado | O Casamento Vermelho acaba em cerca de 70 dias; Tywin só pode morrer depois dos 250. As outras cadeias conferem se ele vive |
| Joffrey e Tommen | Tudo depois da morte olha para quem está no Trono |
| Margaery em dois lugares | A cadeia da Cersei só começa com ela na corte e livre |
| Myrcella em dois lugares | Cada passo confere se ela está em Dorne |
| Oberyn, Arys, Gregor | Os eventos conferem antes; no combate, se um falta, o julgamento segue sem campeão |
| Entrada dupla em 8299 e 8300 | Cada cadeia tem uma marca global e só começa uma vez |

## Chances com todos na IA

Contas de `ferramentas/simula_cadeias.py`, 40.000 partidas por data. Não contam guerras, doenças e viagens de fora.

| O que acontece | 8299 | 8300 |
|---|---|---|
| Joffrey morre na festa | 42% | já morto |
| Oberyn morre no combate | 18% | já morto |
| Tywin morre | 11% | já morto |
| Robb morre nas Gêmeas | 11% | já morto |
| Robb é preso nas Gêmeas | 3% | - |
| Bolton recebem o Norte | 9% | já têm |
| Ramsay mata Roose | 3% | 30% |
| Bolton caem | 2% * | 25% * |
| Jon leva os punhais | - | 50% |
| Jon morre de fato | - | 4% * |
| Margaery é presa | 10% | 60% |
| Cersei é presa | 9% | 36% |
| Septo explode | - | 1% |

`*` Depende de uma hipótese minha: a força de cada lado na guerra do Norte, ou 85% de chance de Melisandre estar na Muralha. A conta também não separa a entrada de Porto Branco na guerra do Stannis.

A morte do Robb é rara porque pede três coisas seguidas: quebrar a promessa (dois terços), o acordo de Walder, Tywin e Roose, e Robb aceitar o convite. A morte dele com Roose recusando também conta.

## Janelas por personagem

Média na partida e o mês mais cheio, só com estas cadeias e as do AGOT ligadas a elas.

| 8299 | Total | Mês cheio | 8300 | Total | Mês cheio |
|---|---|---|---|---|---|
| Trono | 3,0 | 2 | Jon | 10,2 | 6 |
| Robb | 2,4 | 3 | Doran | 5,0 | 3 |
| Tywin | 1,9 | 2 | Roose | 2,9 | 1 |
| Walder | 1,8 | 4 | Cersei | 2,7 | 2 |
| Mace | 1,5 | 1 | Ramsay | 2,6 | 1 |
| Doran | 1,4 | 3 | Manderly | 2,0 | 2 |

- **Jon, 6 no primeiro mês:** é a sequência do próprio AGOT (`affc_jon_snow.1` a `.7`, uma a cada 5 dias). O motim só chega meses depois. Não mexi nela.
- **Walder, 4:** só quando a trama anda sem parar, e cada janela responde à anterior.

## Desempenho

- Nenhum dos eventos roda por pulso, por tempo médio ou por `on_action`. Cada um é chamado por outro.
- Em 8300, o começo agenda só quatro eventos: Roose, Cersei, Doran e Jon. Em 8299, nenhum a mais no dia 0.
- Nenhuma busca no mundo inteiro. As buscas ficam na corte, nos vassalos ou na família, uma vez por cadeia.
- São 113 KB de eventos, 0,4% do total do mod.
