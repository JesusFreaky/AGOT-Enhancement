# Desync do primeiro dia: proposta

22/12/2026, ramo `develop`. **Nada daqui foi aplicado.** É leitura do código: não há log nem pasta de OOS de uma partida em rede, então a causa continua hipótese. Base: seção 1 de `LEVANTAMENTO.md` e `primeiro_dia.csv` (feita antes do corte das regiões).

## O que os registros mostram

- O AGOT Enhancement foi aberto em 22/12, por volta das 15h43. Ficaram só os arquivos de cache; nenhum save.
- O jogo grava os logs em `Crusader Kings II\logs`, comum a todos os mods, e as sessões seguintes, com outro mod, gravaram por cima. Não sobrou nada dessa sessão.
- Não há pasta de OOS em nenhum lugar.

## Onde procurar

Vocês salvam com 1 dia, saem e entram de novo, e a partir daí funciona. A cadeia do início tem 92 eventos no dia 0, 67 no dia 1 e 413 nos dias 2 e 3. Estes últimos rodam **depois** do recarregamento, sem problema relatado. Isso aponta para os dias 0 e 1 (hipótese).

No dia 0, `roberts_rebellion.1` monta o mundo de uma vez: artefatos, linhagens, títulos, famílias inteiras criadas por sorteio (`.150` e `.151`) e donos das ruínas (`unoccupied.1`). Se um único sorteio sair diferente em uma máquina, todos os seguintes saem diferentes.

## Primeiro passo: um teste, sem mudar o mod

1. As mesmas pessoas, a mesma data, começando do zero, sem salvar, até o dia 5.
2. Repetir em outra data. Se falhar em uma e não na outra, a diferença entre as duas limita a busca.
3. **Quando der desync, ninguém abre o jogo de novo antes de copiar** a pasta `Crusader Kings II\logs` e a pasta de OOS, se houver, de cada pessoa.

Comparar os arquivos das duas máquinas mostra o que divergiu primeiro.

## Mudanças propostas, do menor para o maior risco

| # | Mudança | O que muda no jogo | Risco |
|---|---|---|---|
| 1 | Avisar em rede para não usar a regra de casamento da IA em "custom": `GR.566` depende de quem é o anfitrião | Nada | Nenhum |
| 2 | Tirar da cadeia do dia 0 o que não se aplica à data, testando a data antes de chamar | Nada, se cada teste repetir a condição do próprio evento | Baixo |
| 3 | Passar para o dia 2 ou 3 os enfeites que ninguém lê no dia 0: rivalidades (`dynastic_rivalry.200` a `.204`), guildas (`wildfire.40`), traços de combate | Aparecem dois dias depois | Baixo a médio: conferir quem lê cada resultado antes |
| 4 | Dividir `.150` e `.151` em grupos, um por dia: reis, duques, condes, barões | Famílias aparecem ao longo dos primeiros dias | Médio: quem morre ou casa antes da sua vez |
| 5 | Trocar os laços com sorteio de `.150` e `.151` por quantidade sorteada uma só vez | Famílias um pouco diferentes; mesma média se bem calculado | Médio |
| 6 | Criar as famílias no history, e não por evento | As mesmas famílias em toda partida nova | Alto: milhares de personagens em 22 datas |

**Atenção aos itens 3 e 4:** se a causa for um sorteio que diverge, atrasar só empurra o desync para o dia 2 ou 3. Eles ajudam se a causa for o excesso de trabalho no mesmo dia. É o teste que diz qual é o caso.

## Recomendação

Fazer o teste primeiro. Os itens 1 e 2 podem entrar sem ele. Do 3 em diante, só com os arquivos do desync em mãos: sem eles, seria mudar o começo de todas as partidas no escuro.
