# Robb, os Frey e o Casamento Vermelho

## A escolha de Robb (`clash_of_kings.500`, início de 8299)

| Opção | Efeito |
|---|---|
| Cumprir a promessa | Fica com Roslin, +50 prestígio, Olyvar vira guarda-costas e amigo, Arya fica prometida a Elmar |
| Casar com Jeyne | Separa de Roslin, -50 prestígio, +30 piedade, o Crag fica neutro, Raynald vira guarda-costas; os Frey se ofendem e tiram as tropas da guerra |
| Outra aliança | Separa de Roslin, -50 prestígio; os Frey se ofendem e tiram as tropas |

No AGOT as três tinham a mesma chance para a IA. Desde a teste-27: cumprir 5, Jeyne 80, outra aliança 15.

## Como era no AGOT

A cadeia não existia. Só havia textos em inglês de 70 a 80, os dois últimos provisórios, e uma chamada comentada. No cenário de 8300 o massacre já aconteceu, pela história; isso não mudou.

## A cadeia (teste-12, sem teste em jogo)

Só começa se Robb quebra a promessa, 20 dias depois. Para sozinha se Robb, Walder ou quem for a vez morrer, for preso ou se a guerra acabar.

| Evento | Quem | O que escolhe |
|---|---|---|
| 70 | Walder | Procurar Tywin, pedir só um casamento, ou guardar rancor (fim) |
| 71 | Tywin | Aceitar e sondar Roose, ou recusar |
| 73 | Walder | Tywin recusou: casamento honesto ou desistir |
| 74 | Roose | Aceitar, recusar, ou recusar e avisar Robb |
| 75, 76, 77 | Tywin e Walder | Respostas de Roose; se ele recusa, o plano segue sem ele |
| 72 | Walder | Armar a cilada ou fazer só o casamento |
| 81 | Robb | Aviso de Roose |
| 78 | Robb | Ir confiante, ir com guarda ou recusar. Noivos: Edmure e Roslin; se não puderem, outro nobre e outra Frey |
| 84 | Walder | Robb chegou: seguir ou desistir |
| 82 | Robb | Nas Gêmeas: sentar, manter a guarda armada ou ir embora |
| 79 | Robb | Casamento honesto: os Frey voltam para o lado dele, com 100 moedas |
| 80 | Robb | Casamento Vermelho: lutar ou se render |
| 83, 85, 86 | Walder, Tywin, Roose | Notícias e o Norte para Roose |

**Sinais no 82.** Cilada: pão e sal só depois de pedidos, noiva ausente, capas pesadas no calor, músicos ruins. Honesto: pão e sal na porta e noiva presente.

**Resultado da luta:** sem guarda, 20% de chance de escapar; com guarda, 55%. Render-se deixa Robb vivo, preso pelo Trono, e a guerra acaba.

**Consequências**
- Robb cai: a guerra do Norte termina como vitória do Trono. Roose, se participou, recebe o Norte em 5 dias e legitima Ramsay. Walder recebe 300 moedas.
- Robb escapa: a guerra continua, e os Frey e Roose passam para o Trono.
- Nos dois casos: Catelyn, Smalljon e Dacey morrem se estiverem com ele e forem da IA (se forem de um jogador, são presos); Greatjon e o noivo viram reféns. Um noivo que já seja rei não é preso por Walder.
- Direito de hóspede: -40 de opinião por 50 anos dos senhores de Robb, desonra (30 para Walder, 20 para Roose) e pedido de vingança dos Stark.

**Chance com tudo na IA** (`ferramentas/simula_cadeias.py`): Robb morre em 49% e se rende em 3% das partidas de 8299 (até a teste-26, 11% e 3%). Mortes e guerras fora da cadeia não entram, então em jogo deve ficar perto de 45%. Se Robb é de um jogador, Walder, Tywin e Roose usam os pesos antigos. A sorte da luta não mudou.

**O que abre depois:** o Norte contra os Bolton, se Roose participou (42% das partidas). Coração de Pedra continua só em 8300.

Não feito: Correrrio para os Frey e Arya para Ramsay, que os textos antigos prometiam. As promessas foram tiradas dos textos.

## Roteiro de teste (T38)

Em um jogador. Pausar antes de cada comando e salvar antes do passo 4.

1. Começar em 8299 com Robb (2059) e escolher casar com Jeyne ou outra aliança.
2. Console: `event clash_of_kings.70 127` e depois `play 127`. Escolher o corvo aos Lannister.
3. `play 190` e, em 5 dias, aceitar. `play 87` e, em 5 dias, aceitar. `play 127`: aceitar os avisos e "A fine season for weddings".
4. `play 2059`: em 5 dias chega o convite. Ir confiante. Em 26 dias chega a cena das Gêmeas, e no dia seguinte o Casamento Vermelho.
5. Carregar o save do passo 4 e testar recusar, ir com guarda, ir embora e se render.

O passo 2 dispara o evento antes dos 20 dias. Se o evento 70 aparecer de novo, escolher a última opção.

Olhar: Edmure e Roslin casados; guerra do Norte encerrada; e_north sem dono; k_north com Roose uns 5 dias depois; Walder vassalo do Trono; nenhuma janela com nome interno de texto.
