# Problemas conhecidos

Lista da auditoria estática de 22/12/2026 ([AUDITORIA.md](AUDITORIA.md)), atualizada depois das etapas 1 a 3. A lista veio da análise dos arquivos; em jogo houve só partidas de observação em single player.

## Corrigidos em develop (falta testar em jogo)

AG-001 a AG-009 (IDs repetidos, donos mortos, avisos de dragão, `ambition.600`, `rhoynish_wars`, personagens de cenário, opiniões, `expelled_from_citadel`, cadeias cortadas) e a parte visível de AG-010 (textos). Exceções abaixo.

## Abertos

| ID | Problema | Onde |
|---|---|---|
| AG-002 | Um título com dono morto em 8300: `c_brave_companions` (80012560) | `history/titles/` |
| AG-010 | 18 itens que a auditoria ainda aponta e não são defeito: 11 frases escritas direto no evento ("Ok.", "Damn."), 4 ovos de dragão que nascem depois da mãe e 3 alarmes falsos do controle de impostos | `auditoria/depois/erros.csv` |
| AG-011 | Eventos inúteis e pesados: remoções e filtros aplicados; faltam as trocas de frequência e os duvidosos | `auditoria/EVENTOS.md` |
| AG-014 | Influência na sociedade de 0,3 e 0,5 nos eventos de banco: talvez o jogo só aceite número inteiro | `auditoria/validator/CONFERENCIA.md` |
| AG-013 | Desync do primeiro dia, sem conserto. Causa provável por leitura: as regras do jogo não chegam ao convidado. Sem teste em rede | `auditoria/DESYNC-MAPA.md` |
| AG-015 | Com o jogo pausado no primeiro dia, os vínculos entre dragões e donos não aparecem e o bosque de Winterwood (Winterfell) aparece incompleto. Acerta quando o tempo começa a andar. Nos saves, os vínculos já valem no dia 1; parece ser só a tela | `auditoria/INICIO.md` |
| AG-016 | A teste-25 só rodou em observador, de 8299 a 8311. Falta testar jogando, sozinho e em multiplayer | `auditoria/PARTIDA-8299-T25.md` |
| AG-023 | A teste-24 fecha sozinha uns dois meses depois do início. Consertado na teste-25 e confirmado em observador | `common/objectives/zz_ae_ambitions.txt` |
| AG-024 | A IA junta ouro mais depressa do que gasta e deixa cargos vagos (chanceler 13%, tesoureiro 25%). Ajustado na teste-26, falta medir em jogo | `auditoria/PARTIDA-8299-T25.md` |
| AG-025 | Na Longa Noite, os sete senhores da IA riram da carta da Patrulha. A guerra pesava demais na conta; ajustado na teste-27, falta ver em jogo | `events/long_night_events.txt` |
| AG-018 | A administração da IA (`auditoria/IA.md`) foi conferida só por leitura e script. O ganho real de ouro e o efeito em cercos não foram medidos | `events/ae_ia_events.txt` |
| AG-022 | Ruler Designer: falta ver no jogo a ordem dos traços na tela, as marcas de idade e o menu do segundo dia. O traço que abre as casas extintas continua sendo o do AGOT | `auditoria/RULER-DESIGNER.md` |
| AG-021 | Focos e ambições novos foram conferidos só por leitura e script. Falta ver no jogo os ícones das 12 ambições | `auditoria/FOCOS-AMBICOES.md` |
| AG-020 | A ordem de cavalaria e os escudeiros foram conferidos só por leitura e script. Falta ver no jogo a troca de casa do escudeiro, o duelo com o rival e a sagração | `auditoria/SOCIEDADES.md` |
| AG-019 | O Círculo do Represeiro foi conferido só por leitura e script. Falta ver no jogo se fundo, anel e ícones aparecem certos | `auditoria/SOCIEDADES.md` |
| AG-017 | Os três arcos finais foram conferidos só por leitura, script e simulação. As chances de cada final dependem de hipóteses sobre as guerras | `auditoria/GRANDE-CONSELHO.md` |

## Escolhas de jogabilidade

- **Bônus de combate somados (teste-23):** um mestre de armas no topo do Círculo pode passar de 200 de combate. Conta e ponto de corte em `auditoria/REVISAO-T23.md`.
- **Vassalos cobram recompensa após conquista:** decidido em 22/12/2026, fica sem. Não resta chamada, texto nem marca de `ambition.600`.
- **Dragão que faz toca numa província (`dragon.22`):** as opções de capturar o dragão comparam o dono com a província e parecem nunca aparecer. Ligar mudaria o que a IA faz.
- **Visões da gravidez e dos herméticos:** recriar para Westeros ou deixar sem.
- **Alto Septão pede a deposição de um rival:** precisaria de um motivo de guerra novo.
- **Invasão ândala e visões do hermetismo:** o mod chamava eventos que nunca existiram (`andal.2`, `.6`, `.7`, `.59`, `MNM.1213`). As chamadas saíram; escrever os eventos é escolha.
- **Expulsão da Cidadela:** a marca existe, mas não tem penalidade.

## Logs e desync

- O jogo grava os logs em `Crusader Kings II\logs`, comum a todos os mods, e apaga os anteriores ao abrir. Copiar antes de abrir de novo.
- O desync do primeiro dia não tem conserto no mod. Duas saídas propostas em `auditoria/DESYNC-MAPA.md`.
