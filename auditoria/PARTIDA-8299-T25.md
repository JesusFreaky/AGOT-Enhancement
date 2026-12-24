# Partida de 8299 em observador (teste-25, 24/12/2026)

Saves de 8300 e de 8305 a 8311, com logs, em `saves/2026-12-24 teste-25 observador` (fora do git). Faltam 8301 a 8304: o que aconteceu ali foi lido da história dos títulos e das marcas. Medido com `mede_ia.py` e `mede_partida.py`. Observador não mostra o que só acontece com jogador.

## Fatos

- **Sem queda** de 3/3/8299 até pelo menos 1/1/8311 (último save), com a ambição que derrubava a teste-24 em uso.
- **Log:** três avisos que a teste-11 não tinha. Dois eram nossos (dicas repetidas, consertadas). O terceiro é o `culture` no nome do lobo-gigante, igual ao do AGOT e sem efeito visto.
- **Ritmo:** cerca de 13 segundos por ano. Save de 21,9 MB em 8300 e 29,2 MB em 8310 (28,8 na teste-11). Vivos em 8310: 12.972 (13.054 na teste-11).

## Como Edmure virou rei

Em 22/6/8302, Hoster Tully tomou o Trono de Joffrey. Joffrey tem as marcas de tirano e de guerra civil, e o título mudou por "claim": é o desfecho do evento 45370 do AGOT, em que quem vence a guerra contra um tirano pode ficar com a coroa. A guerra em si não está nos saves, então o caminho é quase certo, não provado. Hoster morreu em 20/9/8302 e Edmure herdou. Morreu em 1/11/8307, em julgamento por combate, por Aegon. O filho Ronnel, de 2 anos, é o rei. Nenhum evento nosso participa da troca.

## Reviravoltas

| O quê | Leitura |
|---|---|
| Tully no Trono (8302) | Regra do AGOT. Plausível |
| O Norte ficou livre (22/11/8299). Robb morreu numa justa em 26/12/8310 e Winterfell foi para Bandon Brune, filho de Arya | Herança normal do jogo |
| Euron tomou a Campina (8303) e perdeu tudo numa revolta contra tirania (8306) | Guerras do AGOT; só os saques de 8300 são nossos |
| Daenerys tomou Meereen em 5/3/8302 e perdeu em 31/8/8302; foi presa, casou com Andrik, Rei das Ilhas, e perdeu a guerra pelo Trono em 12/8310 | Guerras e casamento da IA. Estranho, sem sinal de defeito nosso |
| Os Outros atacam a Muralha desde 8305; Jon e Jaime morrem no mesmo dia (9/4/8306) | Guerra do AGOT |

## As cadeias

| Cadeia | O que houve |
|---|---|
| Casamento Roxo | Festa em 30/9/8299, Joffrey vivo (a chance de morrer é de uns 40%) |
| Cersei, Casamento Vermelho, Coração de Pedra | Não começaram: Joffrey não morreu e não há marca de Robb quebrar a promessa |
| Sansa | Joffrey a executou em 21/12/8299 |
| Motim | Só existe no cenário de 8300 |
| Euron | Duas assembleias (8299 e 8301) e o ataque à Campina |
| Jovem Griff | Desembarcou em 3/3/8300; perdeu a guerra pelo Trono em 25/12/8306 |
| Dorne | Plano em 4/2/8300, sem guerra pelo Trono |
| Daenerys | Partiu em 15/9/8302 |
| Longa Noite | Os sete senhores que receberam a carta riram dela. Suspeita: sem ouro, a IA só tem as opções de recusar |
| Grande Conselho | Não abriu: os Outros não foram vencidos |

## IA em dez anos (teste-11 e teste-25)

| | Teste-11 | Teste-25 |
|---|---|---|
| Guarda doméstica em castelos, novas | 268 | perto de zero |
| Vilas de castelo e mercados, novos (até 8311) | poucos | 67 |
| Ouro guardado, metade dos condes | 47 | 83 |
| Governantes sem chanceler, no fim | 16% | 13% |

A IA parou de gastar em guardas e constrói renda, mas junta mais ouro do que gasta: a revisão anual só começava com 225 de ouro, e só 2% dos condes chegam lá.

**Correção.** A primeira versão dizia que mais da metade dos governantes estava sem chanceler. Era erro da conta: conselheiro com terra aparece no save como patrão de si mesmo e contava como cargo vago. Certo, em 8311, para 653 governantes com conselho de verdade: chanceler 13%, marechal 22%, tesoureiro 25%, espião 22%, castelão 10%, conselheiro espiritual 57% (muitas religiões exigem sacerdote; na teste-11 eram 70%). Dos 89 sem chanceler, 40 eram barrados pela triagem do nosso evento (25 de ouro e renda 2).

## Os dois casamentos

- **Casamento Roxo:** aconteceu em 30/9/8299. Joffrey saiu vivo e Tyrion foi para a Patrulha da Noite, o que combina com Tyrion acusado e julgado (inferência, o save não guarda a cena). Só com IA, Joffrey morre em perto de 42% das vezes.
- **Casamento Vermelho:** Robb cumpriu a promessa aos Frey, uma de três respostas com o mesmo peso. Walder também morreu no 13º dia, antes de a cadeia começar. Só com IA, Robb morre em perto de 11% das campanhas e é preso em 3%.
- As contas vêm dos pesos dos eventos. Não há defeito, nada mudou.

## Sociedades

- **Círculo do Represeiro:** um membro só, a partida toda. Em 8305 era Moqorro, um sacerdote vermelho. Defeito nosso.
- **Ordem de cavalaria:** 34 membros em 8300, 27 em 8305, 22 em 8311, todos do primeiro dia. Defeito nosso.
- **Torneios:** a marca de campeão de torneio local aparece 22 vezes em 8305 e 74 em 8311. A dos grandes ficou em 3.

## Consertado depois da partida (sem teste em jogo)

1. O Círculo agora nasce só com povo livre, fé de além da Muralha ou deuses antigos com o dom. Em 8300 havia 81 candidatos de além da Muralha.
2. No CK2 a IA não pede para entrar em sociedade. Agora, a cada 2 anos, cada membro tem 40% de chance de trazer alguém, até 20 no Círculo e 45 na ordem.
3. No motim e no julgamento de Cersei, a dica certa e a errada apareciam juntas.
