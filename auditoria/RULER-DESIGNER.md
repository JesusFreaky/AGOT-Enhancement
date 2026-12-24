# Ruler Designer (24/12/2026)

Feito em develop, sem teste em jogo. Exige campanha nova: a ordem dos traços mudou e saves antigos quebram.

Referência, só lida: o mod Ruler Designer Unlocked e a versão dele no `Vanilla Enhancement 2.0`. Texto, eventos e ícones daqui são novos.

## O que mudou

- **Custo zero.** Em `common/defines.lua`, todos os `COST_*` de `NRulerDesigner` são 0. O custo próprio de cada traço também é 0. O jogo só usa esses valores na tela de criação.
- **Idade.** A idade da tela é 16 mais os custos. Com tudo zerado seria sempre 16, então há sete marcas: +1, +2, +3, +5, +10, +20 e +30. Limite de 80 (era 50). As marcas somem no segundo dia.
- **More Options.** Um traço que abre um menu no segundo dia: ouro, prestígio, piedade e tropas. Dá para voltar ao menu até fechar; depois não abre mais. As tropas não custam manutenção e não repõem perdas.
- **Ordem.** Os traços da tela estão num arquivo só, `common/traits/000_ae_ruler_designer.txt`, lido primeiro.

Nenhum valor de traço mudou: script comparou as 593 definições antes e depois.

Para mudar a lista: editar os grupos em `ferramentas/ruler_designer.py` e rodar de novo.

## Grupos, na ordem da tela

Partida, educação, personalidade, infância, estilo de vida, combate e comando, corpo e mente, saúde e cicatrizes, casa e passado, dom e bichos e magia, tolerância de fé.

## Entraram

| Traços | Motivo |
|---|---|
| Cavaleiro | Só bônus; torneios e duelos leem o traço sem pedir escudeiro antes |
| Saqueador (Reaver) | Primeiro degrau; os outros dois já estavam na tela |
| Astrônomo, cartógrafo, herbologista, justiciar, linguista, metalurgista, relojoeiro, viajante, médico renomado | Estilos de vida completos |
| Gordo, subnutrido, caolho, maneta, perneta, cego, estressado, deprimido | Corpo e saúde; os eventos já lidam com eles |
| Alce, mamute, troca-peles, vidente verde | Nossos; funcionam fora do Círculo |
| Imortal | Funciona sozinho. Forte de propósito: é sandbox |
| 17 tolerâncias de fé | Só efeito de opinião e religião |

## Saíram

| Traços | Motivo |
|---|---|
| Cavaleiro de dragão | Centenas de verificações esperam um dragão vivo ligado ao dono |
| Filho de consorte, adotado | Dependem de pais que não existem |
| Assassino de parente (tribal), três de sacrifício humano | Marcas de história |
| Quatro de estratégia chinesa | O jogo os remove de quem não tem a marca da corte chinesa |

## Continuam fora

Cargos e votos (Patrulha, Guarda Real, meistre, septão, sacerdotes), Outros, gigantes, mortos-vivos, filhos da floresta, traços de dragão, coroas, espadas com nome, desonra e tirania, bastardo e gêmeo (dependem de parente), escudeiro (depende de mestre), eunuco e celibatário (acabam com a linhagem), doenças, gravidez, incapaz, escravidão, facções de Volantis, traços internos e os quatro da Ordem do Juramento.
