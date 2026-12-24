# Focos pessoais e ambições (24/12/2026)

Feito em develop, sem teste em jogo. Exige campanha nova. Fonte: `ferramentas/focos_gera.py`, que gera `ferramentas/fontes/focos.txt`; eventos `af.*`.

## De onde veio

As melhorias de foco e ambição do Mythological que servem fora da mitologia estão no `Vanilla Enhancement 2.0` (`ve_focus*`, `ve_ambition*`). Serviram de referência; os textos e eventos daqui são novos. Ficou de fora: magia, alquimia, lobisomens, títulos imperiais.

## Focos

O AGOT dá metade do bônus do CK2 em quase todos os focos, de propósito. Isso não mudou. Também não mudou o peso com que a IA escolhe foco: os saves da sessão divergiram ali (`DESYNC-MAPA.md`).

| Foco | Ação nova (a cada 2 anos) | O que faz |
|---|---|---|
| Governo | Hear Petitions | Um de quatro casos, sem repetir até ouvir todos |
| Negócios | Send a Ship East | Lã (seguro), pimenta (35% de perder tudo) ou grão, que vira reserva de inverno |
| Teologia | Keep a Vigil | Uma noite, com texto para a Fé, para os deuses antigos e para os outros |
| Guerra | Call a Muster | Treinar, alimentar ou um combate de paus |
| Família | One Table | Todos no jantar; pode acabar em briga |
| Erudição | Write to the Citadel | Uma pergunta: febre, inverno ou os livros proibidos |

Caça, intriga, sedução e festança já têm ações no AGOT. Os dez focos ganham dois eventos cada no sorteio (peso 60, espera de 10 anos por evento).

Bônus: modificadores de 3 a 10 anos, no máximo +1 em dois atributos, ou de 15% a 60% de chance de +1 permanente.

## Ambições

As 46 principais e as dos outros arquivos do AGOT ficam.

- `obj_have_a_daughter` gravava a marca `obj_have_daughter` e pagava sempre 25 de piedade. Corrigido.
- Dez ganham um prêmio à escolha (`af.1`), no máximo um a cada 5 anos: rei, senhor maior, conselheiro, regente, herdeiro, cinco filhos, estilo de vida, título honorário, combate e aço valiriano.

Doze novas, uma vez por pessoa, só para quem tem terra: Make a Knight, Win a Tourney, Rise in the Society, Fill the Empty Rooms (casa com até 3 vivos chega a 7), Settle an Old Account (só assassinato descoberto), Owe Nobody, Be Ready for Winter, Learn to Command, Bury the Old Hatred, Marry into a Great House, Fill the Hall e Be Heard at the Council.

A IA escolhe pelas condições e por traços. As ações novas pedem 100 de ouro e nenhuma dívida, e a IA só olha para elas a cada 3 anos.
