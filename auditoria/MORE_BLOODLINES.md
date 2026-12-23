# More Bloodlines: o que é e como mesclar

Levantamento de 22/12/2026, comparando três pastas: AGOT original, More Bloodlines e nosso mod. **Nada foi mesclado nem alterado**, e nada foi testado em jogo.

## Resumo

- Acrescenta 500 linhagens (de 147 para 647), 1.224 eventos, 642 personagens e 591 títulos. Pesa 336 MB.
- **Copiar por cima do nosso mod desfaria boa parte do que fizemos.** Ele troca 740 arquivos inteiros do AGOT, e nós também mudamos 237 deles.
- Dá para mesclar por partes. As linhagens e imagens entram com risco baixo; o mapa e os eventos grandes são o difícil.
- Falta permissão. A pasta não diz quem é o autor nem quais são as regras de uso.

## Versão, autores e regras

- **Fato:** não há número de versão, leia-me, créditos nem licença.
- **Fato:** dois arquivos de personagens sugerem membros da equipe: `more bloodlines team.txt` e os `yoren`. Isso não basta para dar crédito.
- **Hipótese:** foi feito sobre um AGOT um pouco mais velho que o 2.2. Os arquivos dele tiram coisas que o 2.2 tem, como a invasão do Imperador Amarelo (398 linhas em `invasion_events.txt`).

## O que traz

| Grupo | Arquivos | MB |
|---|---|---|
| Folhas de brasão | 23 | 96,5 |
| Mapa | 13 | 80,3 |
| Bandeiras | 741 | 45,2 |
| Retratos | 93 | 41,5 |
| Interface (artefatos, linhagens) | 858 | 29,6 |
| Eventos | 124 | 14,2 |
| Modelos | 43 | 8,4 |
| Resto | | 20 |

São 2.898 arquivos: 2.158 novos e 740 que substituem os do AGOT. Desses 740, 101 são idênticos ao original e podem ser ignorados.

O mod somado ficaria bem acima de 1 GB. A mesma limpeza de imagens que fizemos no AGOT cabe nele.

## Conflitos com o nosso mod

| Situação | Quantidade |
|---|---|
| Arquivos que nós e ele mudamos | 237 |
| Juntam sem conflito, por script | 88 |
| Têm conflito | 149, com 283 trechos |

- Dos 149, 133 são de história: 117 de títulos e 16 de personagens.
- Os 16 restantes são regras e eventos. Os piores: `far_east_events` (8 trechos) e `roberts_rebellion_events` (3).
- "Sem conflito" quer dizer que os trechos não se tocam. Ainda precisa conferir se o resultado faz sentido.

### O que ele traz de volta dos nossos cortes
- 6 arquivos: personagens de Leng, velhos ândalos e Yi Ti, a Ax Isle (província e título) e `k_hyrkoon`.
- 91 linhas novas citam títulos que tiramos, 78 delas em `more_bloodlines_events.txt`. Quase tudo é Yi Ti e Sombra.
- 7 reinos novos, entre eles Carcosa, que fica além da linha que o Arthur mandou apagar.

### Fundadores antigos

| Situação das 458 linhagens com fundador no histórico | Quantas |
|---|---|
| Fundador vivo em 7898 ou depois: entra como está | 230 |
| Fundador que tiramos, mas vivo em 7898 ou depois | 3 |
| Fundador morto antes, com descendentes, e ainda no nosso mod | 107 |
| Fundador morto antes, com descendentes, e que nós tiramos | 95 |
| Fundador morto antes, sem descendentes, e que nós tiramos | 23 |

As outras 42 das 500 não têm fundador no histórico: ao que parece, nascem por evento ou decisão.

- As 95 podem seguir o que já fizemos: passar a linhagem ao descendente mais antigo que ficou.
- As 23 não servem a ninguém no jogo: imperadores de Yi Ti, Justman, Teague, Hugor, Qarlon, príncipe Garin. O melhor é não trazer.
- Greyiron não aparece. O herói Hyrkoon aparece, e o reino dele foi cortado.
- Ele acrescenta 142 personagens mortos antes de 7898, 133 nascidos antes de 7000. O mais antigo é do ano 1. É o que o Arthur pediu para podar.

### Mapa
- São 80 províncias novas; o limite sobe de 1.200 para 1.282.
- Troca os seis arquivos .bmp do mapa. Não dá para mesclar esses arquivos por texto.
- Parte das províncias fica em áreas que tiramos: Carcosa, Yi Ti, Gogossos e Basilisco.
- Nosso mod não mudou os .bmp. Então daria para usar os dele inteiros e fechar as áreas cortadas como já fizemos.

## Erros do próprio submod

- 3 IDs de evento repetidos: `dragon.2399`, `mbs_personal_sigil_events.2` e `mbs_stepstones_events.14`.
- `common/scripted_effects/00_scripted_triggers.txt` é uma cópia de 10.000 linhas do arquivo de gatilhos na pasta errada. Não deve entrar.
- 55 chamadas a eventos inexistentes. Algumas são do próprio AGOT; as de `MBS_crownlands` parecem diferença de maiúsculas.
- 62 eventos rodam sozinhos, 27 sem filtro largo.
- 5 deles não têm tempo médio e podem disparar assim que a condição valer: `mbs_redhills.3`, `mbs_moat_cailin_rebuild.5`, `mbs_orys_stormlander.1`, `more_bloodlines.88` e `.89`. É um risco para o desync do primeiro dia.
- Acrescenta cerca de 250 linhas aos pulsos anuais.

## Poder das linhagens

- 272 dão marcial (até +2) e 156 dão combate pessoal (até +5). As linhagens do AGOT não dão nenhum dos dois.
- 11 ajudam a chocar dragões, com peso de até 3,5, e 14 a domar, com até 2,5. É o mesmo teto do AGOT, mas agora em muito mais famílias.
- 31 dão imposto, até +10%. O máximo do AGOT é 5%.
- 58 dão atração, até +20, o mesmo teto do AGOT.
- A do Rei da Noite tira 50 de opinião geral e dá 70 com os Outros.
- **O maior risco é acumular.** Um personagem herda várias linhagens, e com 647 em jogo isso fica comum depois de algumas gerações.

## Plano de mescla, por etapas

Cada etapa seria um commit, com a conferência por script e um teste em jogo antes da próxima.

| Etapa | O quê | Risco | Esforço |
|---|---|---|---|
| 0 | Permissão e créditos do autor | Bloqueia a publicação | Do Arthur |
| 1 | Linhagens com fundador vivo em 7898 ou depois, com imagens e textos | Baixo | Médio |
| 2 | Linhagens antigas com descendentes: 107 diretas e 95 passadas ao herdeiro | Médio | Médio |
| 3 | Artefatos, traços, apelidos e títulos menores | Baixo | Médio |
| 4 | Eventos novos por tema, com filtros e IDs corrigidos | Médio a alto | Alto |
| 5 | Os 88 arquivos que juntam sozinhos, depois os 16 de regras | Alto | Alto |
| 6 | Mapa, 80 províncias, títulos e os 133 arquivos de história | Alto: quebra saves | Alto |
| 7 | Limpeza de tamanho e equilíbrio | Baixo | Médio |

As etapas 1 a 3 já dão a maior parte do que o nome do submod promete, sem mexer no mapa.

## Escolhas do Arthur

1. **Quem é o autor?** Sem permissão dele, a mescla pode ficar para uso próprio, mas não deve ser publicada.
2. **Mapa:** trazer as 80 províncias ou ficar só com linhagens, artefatos e eventos? Recomendo começar sem o mapa.
3. **Yi Ti, Carcosa, Gogossos e Hyrkoon:** recomendo deixar de fora, como nos nossos cortes.
4. **As 23 linhagens sem descendentes:** recomendo não trazer.
5. **Poder:** manter como está ou reduzir as que somam combate, imposto e dragões?
6. **Mesclar dentro do mod ou manter como submod compatível?** O submod separado resolve melhor a questão da permissão e do tamanho.
