# Voltar de um cenário posterior muda o começo da partida

Lido dos logs e saves de oito partidas em 7898. O `game.log` mostra o que o motor faz ("Executing History from A to B").

| Partida | Caminho no menu | Marqelo começa como |
|---|---|---|
| teste-1, teste-3, teste-7 (duas) | direto: 7898 | Triarch |
| teste-2 | 7898 → 7932 → **volta** a 7898 | Emperor |
| teste-10, herança do filho | 7898 → 8300 → **volta** a 7898 | Emperor |
| teste-10, eleição que funcionou | a mesma sessão, depois de Resign | Triarch |

A primeira duplicata da teste-1 não tem `game.log` com o caminho guardado aqui, só o resultado.

## Fatos

- O menu sempre carrega 7898 primeiro. Ir para uma data posterior só avança o history. Voltar para uma anterior executa "de 8300 a 7898", sem recomeçar do zero.
- Resign recomeça do zero (-1 → 2 → 7898). O começo seguinte saiu quase igual ao de um jogo recém-aberto: 6 linhas diferentes no `ai.log`, contra 308 no começo sujo.
- No começo sujo: Marqelo é feudal, e não triarca; dois condes dele, Qavo e Rhogar, deixam de ser "Freeholder"; um senhor do Norte ganha título de comandante; cerca de 70 a 80 senhores e chefes gerados pelo jogo são outras pessoas. O `error.log` da mesma sessão aponta donos gerados que "estão mortos" pelo history.
- O CK2 original usa `set_government_type` 1 vez no history; o AGOT, 100; o nosso, 68. O original também usa `effect`, em quantidade bem menor. Não temos logs do original, do Mythological nem do CleanSlate voltando de data, então não sabemos se lá acontece.

- Abrir só o Custom Game não volta de data: a sessão de 23/12 à noite, parada nessa tela, tem só o carregamento até 7898 e nenhuma linha em `historical_setup_errors.log`.
- Os quatro começos certos com o caminho registrado depois de abrir o jogo foram direto a 7898; o quinto veio depois de Resign, também direto. Os dois errados voltaram de data. Nenhum contraexemplo.
- As cinco eras da primeira tela (7998 a 8299) são todas posteriores a 7898, que tem `custom_start = yes`.

## Contra a hipótese, ou em aberto

- São só dois casos errados, ambos no AGOT Enhancement.
- O CK2 original também permite voltar de data e não temos registro de erro lá. Não sabemos o que ele deixa para trás.
- Não provamos que voltar de data cause o desync: falta teste em rede.
- **Clicar numa era e depois abrir o Custom Game:** Arthur diz que "vai direto" (23/12, 20h55), e o `game.log` dessa sessão só tem o carregamento até 7898, sem passar por outra data. Suspeita descartada, salvo se o log ainda não tiver sido gravado.

## Hipóteses

- Desync do primeiro dia: se um PC voltou de outra data e o outro não, os dois começam com mundos diferentes. Falta teste em rede.
- Marcas, prédios e artefatos do history podem ficar presos. Nenhum save de começo sujo que passou por 8300 foi guardado.
- Avançar (7898 → 7998) parece seguro, mas não há dois começos para comparar.

## Correção (candidata teste-11, sem teste em jogo)

`ae_comeco_limpo_effect`, chamado no início de `roberts_rebellion.1`, antes dos sorteios:
1. devolve a Volantis o governo de triarca, a lei de eleição e o governo dos condes de cidade;
2. apaga 32 marcas globais que o history só grava depois da data escolhida (preventivo).

Num começo limpo não muda nada. **Não resolve** os senhores gerados diferentes: isso é sorteio do motor antes de qualquer evento. Substitui o ramo `volantis-dia0`.

## Teste (uma sessão só)

1. Abrir o CK2, começar em 7898 com Baldric Durrandon, salvar sem despausar como `limpo`.
2. Resign. No menu, clicar em 8300 e voltar a 7898. Começar com Baldric e salvar sem despausar como `cliquei`.
3. Resign. Começar em 7898 sem clicar em outro cenário e salvar como `resign`.

Comparar os três mostra tudo o que fica preso e se Resign limpa mesmo.

## Um passo geral para os governos?

Não vale a pena agora. Entre os governantes que aparecem nos dois inícios, só os de Volantis mudam de governo por causa conhecida, e a teste-11 já os corrige. Para saber de outros falta o par de saves `cliquei` e `limpo`.
