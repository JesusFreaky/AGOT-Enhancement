# Cersei e o Alto Pardal

24/12/2026. Conferido por script, **sem teste em jogo**. Arquivos: `queens_trial_events.txt`, `16_ae_rainha.txt` (gatilhos e efeitos) e `00_ae_rainha.csv` (78 textos, só em inglês).

## Quando começa

Uma vez por partida, com Cersei viva e livre, um filho dela no Trono e Margaery livre na corte.

- **8300:** 60 dias depois do início.
- **8299:** 150 dias depois que os Tyrell mantêm o pacto no Casamento Roxo. Se a Fé ainda não tem espadas, a denúncia arma os Filhos do Guerreiro e os Pobres Companheiros pelo evento do AGOT (`religious.200`).

## A cadeia

| Evento | Quem | O que escolhe |
|---|---|---|
| 1 | Cersei | Denunciar Margaery, fazer as pazes ou cortar o pão da Fé |
| 2 | Alto Septão | Prender Margaery ou dispensar o acusador |
| 3 | Senhor da Campina | Marchar, investigar a testemunha, confiar ou romper com o Trono |
| 4 | Alto Septão | Chamar Cersei, encerrar ou condenar Margaery |
| 5 | Cersei | Ir ao Septo, recusar ou fugir para o Rochedo |
| 6 | Tywin, se vive e governa; senão, o Trono | Deixar a Fé julgar, pagar ou desarmar a Fé |
| 7 | Cersei, presa | Confissão e caminhada, combate ou sete septões |
| 8 | Alto Septão | Caminhada, cela ou morte |
| 12 | Cersei | O fogovivo que Qyburn achou: tirar ou guardar |
| 9 | Cersei | Encerrar, desarmar a Fé ou usar o fogovivo |
| 13 | Senhor da Campina | Resposta à condenação de Margaery |

**Julgamento:** no combate, 75% com Qyburn livre na corte e 45% sem ele. Com os sete septões, 30%. As janelas dizem isso em palavras.

## Ligação com o Casamento Roxo

- Tywin vivo deixa a Cersei da IA bem menos disposta a denunciar, e é ele quem decide o resgate.
- Se os Tyrell foram acusados ou levaram Margaery para casa, a cadeia não começa.
- "Romper com o Trono" usa as mesmas marcas de lado do Casamento Roxo.

## A explosão do Septo

Só aparece se Qyburn vive, está livre, e Cersei guardou o segredo no evento 12. A IA raramente chega lá.

- **Aviso:** o Alto Septão recebe um sinal e pode procurar, com 70% de chance de achar. Um jogador na Campina recebe uma carta anônima e pode tirar Margaery da cidade.
- **Quem morre:** o Alto Septão, mesmo se for um jogador. Margaery, Kevan, Mace e o líder dos Filhos do Guerreiro morrem só se estão em Porto Real e são da IA.
- **Custo:** 1.000 de piedade, 200 de prestígio, excomunhão, a Campina contra o Trono e o próprio rei traído. O rei não morre.
- **Para desligar:** em `queens_trial.9`, opção C, trocar o conteúdo de `trigger` por `always = no`.

## Não se sabe sem jogar

- Se o traço de excomungada é aceito e retirado sem efeito estranho.
- Se Cersei, dona do Oeste em 8300, governa normalmente enquanto está presa.

## Depois do fogo

24/12/2026, sem teste em jogo. Se o Septo explode, quatro janelas respondem, uma por personagem:

| Dia | Quem | Escolhas |
|---|---|---|
| 7 | Cersei (`.15`) | Limpar as ruas, abrir os celeiros ou culpar o Rei Louco (1 chance em 4 de acreditarem) |
| 10 | Senhor da Campina (`.16`) | Deixar o reino, exigir Cersei ou ficar |
| 20 | Novo Alto Septão (`.17`) | Tirar a bênção da coroa, exigir Cersei ou rezar |
| 35 | O rei (`.18`) | Proteger a mãe, mandá-la ao Rochedo ou prendê-la |

- Se a Campina exigiu Cersei e o rei a protege, a Campina **sai do reino**.
- Proteger Cersei irrita todos os grandes senhores por 5 anos. A cidade fica em crise de 1 a 5 anos.
- Cersei nunca é coroada por esta cadeia.
