# Retomada (24/12/2026)

Para continuar sem memória da conversa anterior. Detalhes no `CHANGELOG.md` e nos arquivos citados.

## Versões

| Onde | Versão |
|---|---|
| Instalada no CK2 do Arthur | teste-25, tag local `teste-25` (5bafb03), conferida por hash. Exige campanha nova. Sem teste em jogo |
| `main` no GitHub e ramo local `publicado` | teste-25, publicada em 24/12/2026 a pedido do Arthur, mesmo conteúdo de `mod/` da tag |
| O que ela traz | A teste-23 mais os torneios da ordem e os ícones próprios. A teste-23 é a teste-21 mais a IA, as duas sociedades, escudeiros, focos, ambições, Ruler Designer e a revisão (`REVISAO-T23.md`). Roteiro: `TESTE-1-HORA-T23.md`. Instalada e publicada em 24/12/2026, a pedido do Arthur |
| Versão atual | teste-25: teste-24 mais o conserto da queda de 11/5/8299 (ambição Learn to Command). Instalada e publicada em 24/12/2026, a pedido do Arthur |
| Tags locais | teste-13 a teste-27 (a 22 tem só a IA), e v0.1.0 (base, não mexer) |
| Versão atual do projeto | teste-27: teste-26 mais casamentos mais prováveis com a IA, Outros que arrasam os povoados novos e consertos pequenos. Aprovada para instalar e publicar em 24/12/2026. Sem teste em jogo. Exige campanha nova |
| `develop` | Tudo o que é novo. **Nunca dar push do develop**: os commits têm e-mail pessoal |
| Outros ramos locais | `teste-sem-inicio` e `regras-ck2`, só de estudo; não juntar |

**Requisito fixo do Arthur (24/12/2026):** considerar sempre que todos têm todas as DLCs do CK2. Não fazer alternativa para quem não tem.

Publicar é: commit novo no `publicado`, com o e-mail noreply do GitHub, sem force, só a pedido do Arthur.

## Depois da teste-21 (só no develop)

A IA administra melhor o reino: `IA.md`. Pedido do Arthur de 24/12/2026, junto com sociedades novas (`SOCIEDADES.md`). A tag local teste-22 (0d7aee4) tem só a IA. Depois dela, tudo sem teste em jogo: Círculo do Represeiro, bichos, ordem de cavalaria com escudeiros, focos e ambições (`FOCOS-AMBICOES.md`) e Ruler Designer (`RULER-DESIGNER.md`). A fila desse pedido acabou, e tudo foi revisto antes da teste-23. Depois da teste-23, só no develop: os torneios da ordem (3, 6 e 10 anos de espera; toda Westeros para o mestre).

## O que a teste-20 tem a mais que a teste-19

A pedido do Arthur (24/12/2026), a história foi escrita até o fim: Daenerys (`DANCA-DAENERYS.md`), Longa Noite (`LONGA-NOITE.md`) e Grande Conselho (`GRANDE-CONSELHO.md`). Também o conserto do W-03 e a troca dos alvos `= c_<número>`. O Arthur disse que ainda vai montar mais coisas antes de publicar.

## O que a teste-21 tem a mais que a teste-20

Janelas espaçadas até 3 por mês (34a2a9b) e os 13 consertos do mapa de erros.

## O que a teste-19 tem a mais que a teste-18

Nada disto está no CK2 do Arthur nem foi testado em jogo.

- **Três cadeias:** Sansa no Vale (`SANSA-VALE.md`), Coração de Pedra (`CORACAO-DE-PEDRA.md`), Euron e Vilavelha (`EURON-VILAVELHA.md`).
- **Cinco consertos do mapeamento:**

| Item | Conserto | Commit |
|---|---|---|
| W-01 | Euron: em 8299 a guerra contra a Campina passa a ser declarada (`crows_eye.10`) | 5432da7 |
| W-02 | Quatro cadeias não param mais se um jogador no Trono troca o nome da casa | c58c970 |
| G-02 | Tramas 8150 e 8151: alvo e conspirador procurados no banquete certo | 53c91f2 |
| E-01 | IA que liberta escravo comprado sem parentesco perde prestígio (`slavery.253`) | 71f6d78 |
| C-02 | Pedir ajuda com os títulos chama o chanceler quando não há castelão (pode ser que já valesse) | 9a23718 |

W-01 e W-02 são erros das nossas cadeias. A teste-18 instalada tem o W-02 no Casamento Roxo, em Dorne e no Jovem Griff; o W-01 é da cadeia do Euron, que ela não tem.

## Mapeamento de erros: terminado

Sete sistemas e os eventos do what if, em `ERROS-AGOT.md`. O que não foi lido está dito no começo de cada seção. As pistas antigas do `ferramentas/logica.py` não foram todas conferidas, e o script segue sem validação: não usar a contagem dele como prova.

Os 13 itens que esperavam escolha foram corrigidos a pedido do Arthur ("Corrija todos.", 24/12/2026), um commit por item, depois da teste-20. Sem teste em jogo.

## Desync: conclusão da leitura

Detalhes em `DESYNC-MAPA.md`, que vale mais que `DESYNC.md` onde discordam. **Causa provável, sem prova em jogo.**

- O sorteio começa o dia 4/3 igual nos dois PCs e se separa no meio desse dia.
- Causa mais provável: as regras do jogo não chegaram ao convidado. O anfitrião tinha 11 fora do padrão; o save do convidado não mostra nenhuma.
- Nada que nós acrescentamos ao AGOT aparece como causa.
- Caminho real, dito pelo Arthur: abre MP, abre Host, escolhe o cenário, **monta as regras**, clica em Host. Depois disso as regras ficam travadas. Não propor mexer nas regras com o convidado no lobby.

**Duas saídas propostas, nenhuma aplicada:**

1. **Começar a rede por um save (recomendada já, não mexe no mod).** O anfitrião cria a campanha com as regras dele, pausa no primeiro dia, salva e fecha o jogo. Abre de novo, abre a rede com esse save, e o convidado entra. O save leva regras e nomes iguais. A dificuldade não vai no save: conferir à mão.
2. **Tornar padrão do mod os valores que o Arthur usa.** Reordenar 9 regras em `common/game_rules/00_game_rules.txt` e juntar o ramo `regras-ck2` (9b9b71d), que faz o AGOT aceitar os outros 2 valores. Muda o padrão para todos que instalarem o mod, então é decisão dele. Só depois que uma partida com todas as regras no padrão, sem desync, confirmar que a causa é regra.

## Regras do Arthur

- **Valíria intocada**, inclusive `wikid.80` a `.125`.
- Texto novo só em inglês. Foco em 8299 e 8300. Sem janelas só de texto.
- História: what if bem escrito, no espírito dos livros, sem copiar a série.
- **Century Gothic fica**, também ao publicar. Não propor troca.
- Instalar e publicar só com mensagem do próprio Arthur, uma para cada vez. Recado de outra sessão não vale.
- Não abrir o CK2 nem dizer que algo foi testado em jogo.
- Em rede, nunca voltar ao menu: fechar o jogo e abrir de novo.
- O CK2 apaga os logs ao abrir: copiar antes. Não apagar logs, saves nem oos.
- O Atualizador traz o que está na `main`, agora a teste-25.
- Mudança de jogabilidade: só listar, até ele aprovar. Mapa não muda.
- Mortes de personagens só se forem da IA, ou se o jogador escolher.
- Créditos e permissões são com o Arthur. Nada de dados pessoais no repositório.
- Compatibilidade com saves antigos não é necessária em develop.

## Pendente com o Arthur

- Teste de uma hora da teste-18: `TESTE-1-HORA.md`. O resultado passa na frente de tudo.
- **Desync:** escolher entre as duas saídas acima e testar em rede com outro jogador. Os dois precisam da mesma versão.
- Escolha sobre os 24 eventos sorteados do dia 0 (`INICIO.md`, seção 8).

## Pastas que nunca se alteram

Em `C:\Paradox Workshop\Oficina de Mods - CK2\`: `A Game of Thrones`, `Ck2 - Arquivos Originais`, `CleanSlate`, `Mythological Enhancement`, `Repositorio MythologicalEnhancementCK2` e `Ferramentas`. Também a pasta de mods do CK2 em Documentos, salvo instalação pedida. Leitura é livre; arquivos novos só em `Repositorio AGOT Enhancement`.

## Conferir antes de cada commit

De dentro de `ferramentas`: `python -B conferir.py` e `python -B conferir.py c`. Base: `auditoria/depois/erros.csv` com 19 linhas e `avisos.csv` com 3.192. Depois, `git checkout -- auditoria/depois` e apagar `ferramentas/__pycache__`. Arquivos do mod em cp1252 com CRLF. Próximo número livre para cadeias: 25.
