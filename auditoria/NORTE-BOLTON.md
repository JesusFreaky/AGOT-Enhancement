# O Norte se lembra: Bolton, Manderly e a volta de um Stark

24/12/2026. Conferido por script, **sem teste em jogo**. Arquivos: `north_remembers_events.txt`, `14_ae_norte.txt` (gatilhos e efeitos), `zzz_ae_norte.txt` (guerra) e `00_ae_norte.csv` (72 textos, só em inglês).

## Quando começa

- **Em 8299:** 60 dias depois que Roose recebe o Norte no fim do Casamento Vermelho.
- **Em 8300:** 30 dias depois do início.

Uma vez por partida, sem pulso. Cada passo chama o seguinte. Se os Bolton perdem o Norte, a revolta não acontece.

## A cadeia

| Evento | Quem | O que escolhe |
|---|---|---|
| 1 | Roose | Medo, reféns ou perdão com prata (150). Muda a opinião e a chance de revolta |
| 2 | Porto Branco | Jurar de verdade, fingir ou recusar |
| 3 | Porto Branco, só vindo de 8299 | As tortas de Frey: Jared, Symond e Rhaegar somem, ou partem em paz |
| 4 | Senhor do Norte | Frey sumidos: acusar, cobrar 75 ou deixar passar |
| 5 | Ramsay, só em 8300 | A noiva: crueldade, guardas ou honra |
| 6, 7 | escondido; Ramsay | Theon e a noiva fogem para Stannis ou para a Muralha; soltar os cães (30% de achar a noiva) ou escrever ao Comandante |
| 8 | Roose | Herdeiro: Ramsay, os filhos de Walda ou vigiar Ramsay |
| 9 | Ramsay | Matar o pai ou esperar. Chance de 80%; 40% se é vigiado ou se Roose é de um jogador |
| 10 | Roose, se escapa | Morte, Muralha ou cela para Ramsay |
| 11 | escondido | Ramsay fica com o Norte e o Forte do Pavor; Walda volta às Gêmeas |
| 12 | Porto Branco | Chamar um Stark, abrir as portas a Stannis ou esperar |
| 13 | O Stark, só se for de um jogador | Aceitar ou recusar |
| 14 | Umber, Glover, Reed, Dustin, Karstark, Ryswell e Mormont | Entrar na revolta ou ficar com os Bolton |
| 15 | O novo senhor do Norte | Norte livre ou jurar ao Trono |
| 16 | Senhor do Norte, se vence | Porto Branco: morte, 200 moedas ou perdão |
| 17 | escondido | Começa a guerra |

**Qual Stark:** o senhor de Winterfell, se for Stark; depois Rickon, Bran e Sansa, se estiverem livres e fora das cortes do Trono, do Oeste e dos Bolton. Jon não entra: para ele o AGOT já tem a oferta do Stannis.

**A guerra:** se vence, o Stark recebe o Norte e Winterfell, e o senhor Bolton fica preso. Se perde, os rebeldes voltam a jurar e Porto Branco fica preso. Se o Stark morre durante a guerra, quem vence é Porto Branco.

## Convivência

- **Guerra do Stannis:** enquanto ela dura, a IA de Porto Branco não chama um Stark; pode entrar do lado dele. Se Stannis toma o Norte, a revolta não acontece.
- **Rickon e Davos:** se o Davos já trouxe Rickon, a cadeia usa o mesmo Rickon. Se não, a cadeia o revela, e a busca do Davos não o traz de novo.
- **Greatjon:** preso nas Gêmeas em 8300, então os Umber só entram se ele for solto.

## Roteiro de teste (T45)

Em um jogador, no cenário de 8300. Salvar antes do passo 3.

1. Começar com Roose (87). O evento 1 chega em 30 dias. Escolher medo.
2. Console: `play 80`. A carta chega em 15 dias. Fingir.
3. Console: `event north_remembers.12`, ainda com Wyman. Chamar o Stark. A guerra começa em 10 dias.
4. Olhar: Rickon na corte de Porto Branco, com o nome Stark; Roose do outro lado da guerra; os outros senhores decidindo em 3 dias.
5. Console: `play 2087` e `event north_remembers.9` para ver a faca.

O caminho de 8299 depende do Casamento Vermelho. Seguir o roteiro T38 até Roose receber o Norte e esperar 60 dias.

## Davos, Rickon e o testamento do Robb

24/12/2026, sem teste em jogo. Só em 8300.

- **Davos (`.18`):** 20 dias depois de fingir a jura, Porto Branco pode mandar Davos buscar Rickon. A busca é a do AGOT (`feast_for_crows.6`), que levava em média 18 meses; com o pedido, vem em 5 a 7 meses. Continua pedindo Stannis em guerra pelo Norte.
- **O testamento (`.19` a `.21`):** Howland Reed recebe o papel e pode mandá-lo a Jon. Espera a guerra do Stannis acabar, olhando a cada 120 dias até o fim de 8302. Para se Rickon já apareceu.
- **Jon (`.21`):** queima o papel, ou deixa a Patrulha. A saída usa o mesmo caminho do AGOT para a oferta do Stannis: título provisório e novo comandante. Em 10 dias Porto Branco decide se ergue o Norte por ele. Se perde, fica preso como desertor.
- **8299 fica de fora:** o AGOT já tem Robb legitimando Jon depois da queda de Winterfell (`clash_of_kings.40` a `.45`).
