# Até onde o tamanho ainda pode cair

Levantamento de 22/12/2026. Nada foi testado em jogo.

**Itens 1 a 4 aplicados em 22/12/2026:** 919 para **885,6 MB**; compactado, 357,0 para 350,9 MB. Foram 1.120 imagens, todas conferidas ponto a ponto. O item 2 deu os 13 MB sem usar o formato que gerava dúvida: só entram formatos que o jogo base ou o AGOT já usam. O resto da lista não foi aplicado.

As tabelas abaixo mostram o estado de antes. Medido com `ferramentas/peso.py`, `peso2.py`, `peso3.py` e `peso4.py`.

## Resumo

| Ponto de chegada | Mod |
|---|---|
| Hoje | 919 MB |
| Sem nenhuma perda de imagem, sem tocar em definições (itens 1 a 4) | cerca de 886 MB |
| Sem perda perceptível, se o teste em jogo aprovar (itens 1 a 7) | **cerca de 820 MB** |
| Com perda leve (mais os itens 8 e 9) | cerca de 795 MB |
| Com perda que se nota (mais o item 10) | cerca de 740 MB |

Abaixo disso, só tirando conteúdo: música, telas de carregamento ou retratos.

**O download quase não acompanha.** Compactado, o mod tem uns 357 MB, e a música sozinha é 132 deles. Retratos e mapa somam 370 MB instalados e só 50 compactados. Os itens 1 a 7 aliviam o disco, mas pouco o download.

## De onde vêm os 919 MB

| Grupo | Formato principal | MB | Compactado |
|---|---|---|---|
| Retratos | .dds | 255,5 | 32,7 |
| Música (33 faixas, 138 kbps em média) | .ogg | 134,1 | 131,9 |
| Folhas de brasões (29) | .tga | 126,7 | 46,9 |
| Mapa | .bmp e .dds | 114,5 | 17,6 |
| Bandeiras (1.862) | .tga | 79,5 | 44,4 |
| Interface | .dds e .tga | 56,9 | 22,6 |
| Telas de carregamento (21) | .dds | 44,7 | 25,0 |
| Imagens de evento | .dds | 33,8 | 21,6 |
| Eventos, regras, textos e história | texto | 60,5 | 9,0 |
| Modelos 3D | .dds e .xac | 11,5 | 4,5 |
| Outros | | 1,2 | 0,9 |

## O que ainda dá para ganhar, do menor para o maior risco

| # | O quê | MB | Perda | Risco | Como testar |
|---|---|---|---|---|---|
| 1 | 112 imagens cruas de 32 bits sem transparência passam a 24 bits | 10,2 | Nenhuma | Baixo: o jogo base usa 24 bits em 251 imagens de evento. Em interface há menos exemplos | Abrir eventos, telas de carregamento e as janelas de personagem e religião |
| 2 | Bandeiras, brasões e ícones .tga: tirar transparência inútil, usar paleta e compactar melhor | 13,0 | Nenhuma | Baixo a médio: paleta com compactação não aparece nos arquivos base. Sem ela, o ganho é menor | Ver bandeiras de vários reinos e brasões de casas |
| 3 | Miniaturas das telas de carregamento (as cópias reduzidas dentro do arquivo) | 6,0 | Nenhuma no tamanho cheio | Baixo: quase todas as telas do jogo base não têm | Abrir o jogo em 1080p e ver serrilhado |
| 4 | Texturas de modelos sem transparência: DXT5 para DXT1 | 4,1 | Nenhuma ou quase | Baixo | Olhar as unidades no mapa |
| 5 | Miniaturas dos retratos | 37,8 | Possível serrilhado nos retratos pequenos | Médio: 326 retratos do jogo base não têm, 108 têm | Comparar retratos pequenos da corte e da árvore genealógica |
| 6 | Retratos idênticos guardados com nomes diferentes (62) | cerca de 17 | Nenhuma | Médio: mexe nas definições dos retratos | Ver um personagem de cada cultura afetada, em várias idades |
| 7 | Texturas de cor do terreno: DXT3 sem transparência para DXT1 | 10,5 | Nenhuma | Médio: é mapa, que hoje não deve ser alterado | Olhar terra e mar em todos os níveis de zoom |
| 8 | Tela `load_19`: comprimir como as outras | 6,9 além do item 1 | Faixas leves em áreas lisas. Não passou no teste | Baixo | Ver a tela |
| 9 | Música de 138 para 112 kbps | 18 | Leve; pode se notar com fone | Baixo no jogo, mas é perda sobre perda | Ouvir três faixas às cegas |
| 10 | Interface e imagens de evento reprovadas no teste, em DXT5 ou DXT1 | cerca de 55 | Visível em degradês e bordas | Baixo no jogo | Comparar lado a lado |
| 11 | Música a 96 kbps | 35 no lugar dos 18 | Audível | Baixo | Ouvir |

Os itens 9 e 11 pedem um programa de áudio que não está instalado aqui. Baixar um depende da autorização do Arthur. O ideal seria partir das gravações originais, que não temos.

## O que não compensa

- **Mapa em .bmp (65 MB):** o jogo pede esse formato, sem compressão. Compactado já cai a quase nada.
- **Imagens de evento maiores que a exibição:** não há. Quase todas têm 450 × 150, o tamanho do jogo base.
- **Arquivos idênticos aos do jogo base:** 53, só 0,5 MB. Protegem o mod de trocas feitas por DLC.
- **544 bandeiras repetidas (20,4 MB):** cada título exige um arquivo com o próprio nome.
- **23 repetidas da interface (6 MB):** estão em pastas por religião. Suspeito que o jogo procure pelo caminho fixo, mas não confirmei.
- **Diminuir retratos ou folhas de brasão:** a perda aparece logo.

## Só com escolha do Arthur

- Cada faixa de música vale uns 4 MB, no disco e no download. É o único corte que alivia bem o download.
- Cada tela de carregamento vale de 1,4 a 1,9 MB.
- Francês e espanhol somam 6 MB.

## Sugestão

Aplicar 1, 3 e 4 juntos e testar uma vez em jogo: 20 MB quase sem risco. Depois 5 e 6, que são os maiores: 55 MB. O 2 vale um teste com dez bandeiras antes. O 7 depende de liberar o mapa.
