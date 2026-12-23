# Eventos inúteis e pesados

Levantamento de 22/12/2026, em `develop`, já com o corte das regiões. A parte aplicada está logo abaixo.
É leitura do código por script, não medição em jogo. "Peso" é o número estimado de condições testadas por ano, com os 4.666 vivos do history em 8299. Serve para comparar eventos entre si, não para prever velocidade.

## O que foi aplicado (etapa 5)

As listas e números abaixo são de **antes** da aplicação. Detalhes em `etapa6_resultado.json`.

- **Saíram:** 136 eventos, 178 efeitos, 108 gatilhos e 2 decisões.
- **Ficaram, da lista de remover, 9 eventos:** `valyria.153`, `.157`, `.997` e `.998` (há código mantido que os chama), `6910` e `6911` (os números aparecem no executável do jogo) e `sothoryos.15` a `.17` (têm peso em um sorteio; tirar poderia mudar a chance dos outros).
- **Ficaram 7 scripts que o executável do jogo cita pelo nome**, embora nenhum script os use: `fit_to_lead_troops`, `needs_coronation_trigger`, `can_rename_character_trigger`, `rename_character_effect`, `pagan_baptism_trigger`, `valid_exile_court_trigger`, `will_add_kinslayer`. Ficaram também 3 gatilhos de presságio, usados por efeitos duvidosos.
- **Filtros:** 75 dos 79. Fora: `slavery.12` e `.13` (olham construções diferentes, juntar mudaria o resultado), `mega_wars.901` (já é o mais barato possível) e `valyria.158` (evento de província, sem exemplo desse filtro).
- As trocas de frequência foram lidas e aplicadas depois: ver `ESPACADOS.md`. Os duvidosos não foram mexidos.
- Com a remoção, `HFP.11041` e `essos.161` ficaram sem quem os chame. Não atrapalham.

## Resultado

| Classe | Eventos |
|---|---|
| Remover com segurança | 145 |
| Trocar de frequência | 110 |
| Juntar ou filtrar | 79 |
| Duvidoso | 59 |
| Manter | 11.852 |
| **Total** | **12.245** |

- **Remover:** 78 nunca são chamados, 59 só são chamados por código que nunca roda, 8 têm condição impossível. Não pesam durante o jogo: apagar deixa o mod mais limpo, não mais rápido.
- Também podem sair 179 efeitos, 117 gatilhos e 2 decisões (`massacre_foreigners`, `set_manual_tour_destination`). Outros 8 efeitos e 1 gatilho são duvidosos.
- `dragon.24`, `680` e `unoccupied.499` ainda aparecem em chamadas ou listas: é preciso tirar as referências junto.
- **Duvidoso:** 21 sem chamada no script, mas que o motor pode chamar ou cujo ID aparece em outro lugar; 18 pedem cultura ou religião que ninguém tem depois do corte; 13 não passaram na segunda conferência; os 7 restantes são ganchos para submod, tutorial ou eventos sem efeito.

## Onde está o peso

| Como roda | Peso por ano |
|---|---|
| Sozinhos: o jogo testa cada pessoa a cada 20 dias (50 na corte) | 50,3 milhões |
| Virada de ano e outros pulsos | 24,0 milhões |

- O pulso anual não é o maior peso. Os 110 eventos de "trocar de frequência" somam 20,5 milhões e são todos do primeiro grupo.
- Por pessoa, o pulso anual do AGOT testa menos condições que o do jogo base (cerca de 2.540 contra 3.060). O de 2 anos testa mais (218 contra 112), e os que rodam sozinhos também (883 contra 673 por rodada).
- **Correção:** a AUDITORIA.md diz que o pulso anual passa por "cada governante jogável". Os próprios eventos indicam que passa por todo personagem vivo. Continua hipótese.

## Os 15 eventos anuais mais pesados

| Evento | O que faz | Peso | Proposta |
|---|---|---|---|
| `dynasty.100` | Acerta reivindicações entre reino e império da mesma região | 2.245 mil | Filtrar: testar antes se a pessoa tem alguma reivindicação |
| `MNM.70030` | Baixa a visibilidade de sociedades secretas | 622 mil | Filtrar: testar antes se há visibilidade acumulada |
| `66000` | Parente sem terra pede reivindicação ou título a alguém da casa | 537 mil | Filtrar: atributos e traço antes de varrer a família |
| `TOG.1299` | Cria aventureiros | 530 mil | Manter; tirar o ramo Yi Ti |
| `1999` | Dá traços às crianças | 512 mil | Manter |
| `maintenance.6` | Casamento da IA | 467 mil | Manter |
| `traditional_claims.14` | Reivindicações Bracken e Blackwood | 446 mil | Manter; peso superestimado |
| `traditional_claims.2` | Reivindicação de Porto Real | 412 mil | Manter; peso superestimado |
| `slavery.12` | Põe o traço de dono de escravos | 404 mil | Juntar com `slavery.13`, que tira o mesmo traço |
| `dragon.8` | Manutenção dos dragões | 375 mil | Manter; só dragões passam |
| `78010` | Tutor e filho com maus hábitos | 281 mil | Filtrar: testar antes se é tutor |
| `200000` | Estilo de vida: caça | 238 mil | Manter |
| `200009` | Estilo de vida: duelista | 238 mil | Manter |
| `200005` | Estilo de vida: jardim | 237 mil | Manter |
| `unoccupied.203` | Arruma baronias em ruína | 216 mil | Manter |

Os filtros só mudam a ordem dos testes ou repetem o que o evento já exige. O ganho supõe que o jogo para no primeiro teste que falha.

## O que mudaria para o jogador

- **Remover:** nada, se a leitura estiver certa.
- **Juntar ou filtrar:** nada; os mesmos eventos, com menos testes.
- **Trocar de frequência:** muda um pouco. O evento passa a poder ocorrer só na data do pulso, e a chance precisa ser recalculada a partir do tempo médio. Seriam 58 no anual, 24 no de 2 anos e 28 no de 5. Isso alivia o dia a dia, mas soma trabalho à virada do ano.

## Outros achados

- 12 pares de eventos idênticos (`eventos_repetidos.csv`).
- 20 eventos herdados do jogo base citam o mundo real no texto (Alá, Jesus, Papa, Odin). A lista sai de busca por palavras; falta ler cada um.
- 18 eventos dependem de povos do corte ou sem ninguém no history: 14 pedem cultura de Yi Ti, 2 a religião `old_ones`, 1 os Filhos da Floresta, 1 os Jogos Nhai.

## Como foi conferido

- Segunda passada com outro método (busca por texto) em todos os "remover". 13 eventos e 5 efeitos não se confirmaram e foram para "duvidoso".
- Leitura direta de 14 dos 145 eventos e dos 15 da tabela.

## O que não foi verificado

- Nada foi testado em jogo. Não se sabe se o pulso anual cai todo em um dia ou se espalha pelo ano.
- As 110 trocas de frequência saem de uma regra automática; não li uma por uma.
- Os que rodam sozinhos e mais pesam entre os "manter" (`73557`, `raid_events.98`, `faceless.10`, `nightswatch.1`, `mountain_clans.14` e `.1`) ainda merecem leitura.
- O history não traz artefatos, sociedades nem opiniões formados durante a campanha. Onde faltou dado, o peso foi contado para cima.

## Listas

`eventos_todos.csv`, `eventos_pulsos.csv`, `eventos_decisoes_e_scripts.csv`, `eventos_repetidos.csv`, `eventos_segunda_conferencia.csv`. Para refazer: `python ferramentas/eventos.py` e depois `python ferramentas/conferir_eventos.py`.
