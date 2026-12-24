# Revisão do que entrou depois da teste-21 (24/12/2026)

Leitura do código da IA, do Círculo, dos bichos, da cavalaria, dos escudeiros, dos focos, das ambições e do Ruler Designer. **Nada disto foi testado em jogo.** O verificador (`conferir.py`) ficou igual a antes: 0 erros de sintaxe, nenhum aviso novo em relação à versão anterior.

## Consertado

| Onde | Problema | Conserto |
|---|---|---|
| Armas sob encomenda | Duas opções não conferiam se havia fama bastante | Só aparecem com o valor |
| Escudeiro (`ko.210`) | Se o mestre morria ou largava o menino, ele ficava na corte alheia | Na revisão do ano volta para o pai ou a mãe que governa; também ao ser devolvido em guerra ou resgatado |
| Pedido de escudeiro (`ko.205`) | Se o pai morria ou o menino já não servia, os 100 de fama sumiam sem resposta | Em 60 dias o custo volta e o botão é liberado (`ko.209`) |
| Desafio ao rival (`ko.24`) | O duelo começava mesmo se um dos dois tivesse sido preso ou ido à guerra | Confere os dois; se não der, devolve 100. A marca do duelo some em 60 dias (`ko.31`) |
| Treino (`ko.21`, `.22`, `.28`) | A aula chegava a quem estava preso | Preso não recebe |
| Pajem | O bônus não tinha prazo | Seis anos |
| Trystane | Um cavaleiro da ordem podia levá-lo de Dorne no meio do plano da Arianne | A ordem nunca o oferece |
| Grande bicho | Podia passar de três bichos | O limite vale também aqui |
| Alunos do Círculo | Bran e Jojen podiam ser chamados | Ficam fora |
| Traços novos | Quatro estavam na fonte do Círculo e na tela do Ruler Designer: recompilar criava definição repetida | Só uma fonte |
| Focos | Várias opções pagas não conferiam o ouro | Exigem o valor quando há outra saída. `af.140` e `af.150` são pagas em todas as opções, e ali a decisão já confere o ouro antes |
| Focos e ambições novas | A IA podia usá-los já no primeiro dia | Espera 60 dias (`ae_after_start`) |

## Lido e sem mudança

- **História:** Guarda Real, Patrulha e meistres não entram nem ficam em nenhuma das sociedades (Jaime, Barristan, Jon). Bran não entra no Círculo por conta própria nem vira pajem. Jaime e Barristan podem ter escudeiro. Brienne entra pela porta das mulheres de armas. Podrick segue como escudeiro.
- **Janelas, conta feita no papel:** membro jogador recebe no máximo um caso a cada 2 anos, com umas três janelas, mais as que ele mesmo pede. Cada escudeiro dá cerca de uma por ano, até dois. Os eventos novos de foco são dois por foco, cada um no máximo uma vez a cada 10 anos.
- **Custo da IA:** por ano, uma checagem por governante de conde para cima e até duas revisões escondidas, espalhadas em 330 dias. Uma obra nova só a cada 60 dias, enquanto sobra ouro. O efeito no tempo de jogo não foi medido.
- **Primeiro dia:** a IA administradora entra no pulso anual. No começo do jogo as duas sociedades ganham membros (cerca de 36 e 15).
- **MP:** nenhum gatilho novo sorteia nem depende da máquina local. Isso não prova que não haja desync.

## Bônus somados: escolha do Arthur

O caso extremo, raro, é um mestre de armas que chegou ao topo do Círculo:

| Fonte | Combate |
|---|---|
| Formidable Fighter | 80 |
| Strong | 20 |
| Mamute, urso-pardo e skinchanger | 70 |
| "Tooth and claw" (2 anos) | 20 |
| A Fera aceita | 15 |
| **Total** | **205** |

Um grande guerreiro comum tem 80 a 100. Na cavalaria, o topo dá até 135 (80 + 20 de Strong + 10 do posto + 25 do caminho). Não mudei, porque os bichos fortes foram pedidos. Se no jogo ficar demais, o ponto de corte é o mamute (40) e o urso (25).
