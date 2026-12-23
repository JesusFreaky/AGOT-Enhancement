# Tamanho do mod

Medido sem abrir o jogo. Listas completas em `retirados.csv` e `compactados.csv`; imagens lado a lado (original e nova) em `amostras/`.

| | Antes | Depois |
|---|---|---|
| Mod | 1.049,8 MB | 918,9 MB |
| Compactado em .zip | 391,9 MB | 353,4 MB |
| Arquivos | 7.785 | 7.366 |

O histórico do git guarda os arquivos antigos, então o repositório não encolhe.

## Por pasta (MB)

| Pasta | Antes | Depois |
|---|---|---|
| Retratos | 287,3 | 255,5 |
| Música | 134,1 | 134,1 |
| Modelos de brasão | 131,3 | 126,7 |
| Mapa | 114,5 | 114,5 |
| Telas de carregamento | 112,4 | 44,7 |
| Bandeiras | 95,9 | 79,5 |
| Interface | 57,3 | 56,9 |
| Imagens de evento | 42,5 | 33,8 |
| Eventos e textos | 38,8 | 38,8 |

Francês e espanhol somam cerca de 6 MB: 2,8 e 2,7 dentro das tabelas de texto e 0,6 numa pasta francesa à parte. O som pesa 0,2.

## O que foi feito

- **419 arquivos sem uso saem (33,9 MB):** 315 bandeiras de títulos que não existem mais e 104 imagens que nenhum arquivo cita, a maior parte retratos dorneses antigos. 49 casos em dúvida ficaram.
- **1.190 imagens .tga compactadas sem perda (6,2 MB).** O jogo original e o próprio AGOT já usam esse formato. Cada uma foi reaberta e comparada ponto a ponto.
- **75 imagens .dds em DXT1 ou DXT5 (90,9 MB):** 7 telas de carregamento, 40 de evento, 27 de retrato e 1 de modelo, com as mesmas dimensões e níveis. Mais 135 foram testadas e ficaram como estavam.
- Nenhum arquivo de trabalho (.psd, .xcf, .bak, Thumbs.db) existia. 55 arquivos idênticos aos do jogo (0,6 MB) ficaram, porque protegem o mod de trocas feitas por DLC.
- 548 grupos de arquivos repetidos (52,7 MB) estão em uso com nomes diferentes. Juntar exigiria mexer na definição dos retratos.

## Critério de qualidade

PSNR de 38 dB ou mais, erro de até 12 em 255 em 99% dos pontos, pior bloco até 16, transparência com erro máximo de 20 e áreas lisas até 2,5.

## 50 maiores, depois

- 31.5 MB `map/provinces.bmp`
- 12.9 MB `gfx/coats_of_arms/pattern.tga`
- 12.6 MB `map/world_normal_height.bmp`
- 12.0 MB `gfx/coats_of_arms/pattern2.tga`
- 11.1 MB `gfx/loadingscreens/load_19.dds`
- 11.1 MB `gfx/coats_of_arms/pattern3.tga`
- 10.5 MB `map/topology.bmp`
- 10.5 MB `map/rivers.bmp`
- 10.5 MB `map/terrain.bmp`
- 10.5 MB `map/terrain/colormap_water.dds`
- 10.5 MB `map/terrain/colormap.dds`
- 10.0 MB `gfx/coats_of_arms/pattern_valyrian.tga`
- 8.7 MB `map/terrain/atlas_normal0.dds`
- 8.7 MB `map/terrain/atlas0.dds`
- 8.3 MB `gfx/coats_of_arms/pattern4.tga`
- 7.7 MB `music/the_krakens_daughter.ogg`
- 7.3 MB `gfx/coats_of_arms/dynasties_cadet2.tga`
- 6.6 MB `gfx/coats_of_arms/dynasties_cadet3.tga`
- 5.6 MB `music/what_is_dead_may_never_die.ogg`
- 5.5 MB `music/king_in_the_north.ogg`
- 5.4 MB `music/a_stag_in_a_flaming_heart.ogg`
- 5.3 MB `music/the_kingsguard.ogg`
- 5.1 MB `music/harrenhal.ogg`
- 4.9 MB `music/growing_strong.ogg`
- 4.8 MB `music/euron_crow_eye.ogg`
- 4.6 MB `music/the_titan_of_braavos.ogg`
- 4.5 MB `gfx/coats_of_arms/dynasties_dorne.tga`
- 4.3 MB `gfx/coats_of_arms/dynasties_crownlands.tga`
- 4.3 MB `gfx/coats_of_arms/dynasties_reach.tga`
- 4.3 MB `music/protecting_the_realm.ogg`
- 4.2 MB `music/ours_is_the_fury.ogg`
- 4.2 MB `music/the_free_folk.ogg`
- 4.2 MB `music/cat_of_the_canals.ogg`
- 4.2 MB `music/the_crowned_stag.ogg`
- 4.0 MB `music/tywin.ogg`
- 3.9 MB `music/the_hound.ogg`
- 3.9 MB `music/rhllor.ogg`
- 3.9 MB `gfx/coats_of_arms/dynasties_north.tga`
- 3.9 MB `music/we_do_not_sow.ogg`
- 3.9 MB `music/the_eyries.ogg`
- 3.8 MB `music/jorah_the_andal.ogg`
- 3.7 MB `music/crusaderkings2_maintitle.ogg`
- 3.7 MB `gfx/coats_of_arms/pattern_mongol.tga`
- 3.7 MB `music/Tyrion.ogg`
- 3.6 MB `music/arya_underfoot.ogg`
- 3.5 MB `music/as_high_as_honor.ogg`
- 3.4 MB `music/the_golden_company.ogg`
- 3.3 MB `gfx/coats_of_arms/dynasties_hedgeknightfour.tga`
- 3.3 MB `gfx/coats_of_arms/dynasties_hedgeknightfive.tga`
- 3.3 MB `gfx/coats_of_arms/dynasties_hedgeknightone.tga`
