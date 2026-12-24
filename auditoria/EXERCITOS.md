# Exércitos da IA e atrito

## Fatos

- Limite de suprimento sem bônus: 5 mil da província mais o terreno. Planície 11 mil, colina 9 mil, montanha 7 mil. Estrada real soma 8 mil.
- Teto de atrito por mês: 5% na planície, 7,5% na colina, 15% na montanha. A 15%, 30 mil homens viram 15 mil em 4 a 5 meses.
- Os números de atrito dos defines são iguais aos do jogo base. O AGOT até tira a punição de inverno do jogo base e usa a dele, mais branda (-1, -2 e -4 mil).
- `BASE_AI_ARMY_SIZE` (tamanho que a IA usa para formar exércitos): 10.000 no jogo base e no CleanSlate, 15.000 no AGOT. O CK2Plus não muda esse valor. Não há defines legíveis do Mythological (usa os do CleanSlate) nem do HIP (só o instalador).
- Em 8310, 18 ou mais exércitos do lado do Trono somavam 31 mil homens em Wyl. O limite estimado é de 7 mil a 9 mil.

## O exército da imagem do Arthur

Provavelmente é o "Army of Vylarr", de Joffrey: no save de 8300.1.1 tem 17.791 homens de 22.628, nas terras dos Frey (78), vindo de Greywater Watch (71), a estrada do pântano (terreno marshroad, teto de atrito de 5% por mês, contra 7,5% nas colinas dos Frey). Na imagem são 18.078, no mesmo lugar e com a caveira de atrito. Não há batalha registrada ali nas guerras ativas.

## Perdas (levas em campo, falta em relação ao efetivo cheio)

| Lado | Data | Falta | Mortos em batalha registrados nas guerras ativas |
|---|---|---|---|
| Vale | 8305 | 3.307 de 18.263 | 7 |
| Volantis | 8305 | 16.362 de 38.770 | 0 |
| Robb | 8305 | 26.666 de 67.019 | 26.536 |
| Trono (Joffrey) | 8310 | 25.661 de 56.188 | 97 |

A conta é aproximada: o save não grava atrito, a reposição não aparece e as batalhas de guerras já encerradas somem. Por isso Volantis e Trono podem incluir batalhas que não vemos. O caso do Vale é o mais limpo.

## Feito

`BASE_AI_ARMY_SIZE` de 15.000 para 10.000. Não testado em jogo.

## Fixo no motor

Para onde a IA marcha, quando ela sai de uma província ruim, e a junção de exércitos de aliados diferentes na mesma província. O ajuste acima vale para cada dono, não para a soma da coalizão.

## Opções de jogabilidade (não feitas)

1. Montanha de 2 para 3 mil de suprimento: menos atrito para todos; enfraquece a defesa do Vale e de Dorne.
2. Atrito com o dobro do limite de 2,0 para 1,5: perda mais lenta em qualquer terreno; também ajuda o jogador que empilha tropas.
3. Bônus de atrito só para governantes da IA: ajuda sem mexer no jogador, mas dá vantagem à IA e pede um modificador a mais em cada governante.
