# Ícones próprios no molde do AGOT (24/12/2026)

Pedido do Arthur: nenhum ícone emprestado, todos no mesmo molde do AGOT. Os cinco primeiros traços foram aprovados por ele e não mudaram desde então. Nada foi visto dentro do jogo.

## O que foi feito

| Família | Quantos | Tamanho | Molde | Folha |
|---|---|---|---|---|
| Bichos, troca-peles, vidente verde, um com a árvore | 5 | 24x24 | couro bege; escudo verde | `folha-tracos.png` |
| Traços da cavalaria | 4 | 24x24 | escudo azul (honra) e vermelho (perdição) | `folha-escudos.png` |
| Marcas do Ruler Designer | 8 | 24x24 | escudo cor de pergaminho | `folha-escudos.png` |
| Decisões do Círculo, da cavalaria e ações de foco | 8, 9 e 6 | 28x28 | quadro com fundo em degradê | `folha-decisoes.png` |
| Ambições | 12 | 28x28 | disco colorido | `folha-ambicoes.png` |
| Linhagens | 2 | 96x93 | pano com figura estampada | `folha-linhagens.png` |
| Símbolos das sociedades | 2 | 100x50, 2 quadros | relevo cor de osso; o quadro 2 é o 1 com 20% de opacidade | `folha-sociedades.png` |

Nas folhas, os do AGOT ficam em cima e os nossos embaixo, ampliados e no tamanho real. As figuras são desenho nosso. Molduras, couro, pano e fundos vêm do AGOT.

## Fundos das sociedades

- **Círculo:** a parede verde da Guilda dos Alquimistas, do AGOT, que não tem emblema, e o pergaminho dela nas missões.
- **Cavalaria:** a parede cinza dos bancos do AGOT, sem a moeda (`parede-cavalaria.png`). O lugar da moeda foi refeito com os tijolos da parede dos Alquimistas. O painel do lado e o pergaminho são os que o AGOT usa nos bancos.

## Arte do jogo que continua

- Aro do retrato, moldura da moeda e moldura da influência das duas sociedades: são do CK2. As sociedades do AGOT também usam as do CK2.
- Modificadores: o ícone 1 e o 18 da tira do jogo. Peças da forja: os artefatos do AGOT. Imagens de evento: as do jogo.

## Refazer ou conferir

`python -B ferramentas/icones_tracos.py folha|grava`, `ferramentas/icones.py folha|grava`, `ferramentas/icones_grandes.py folha|grava`. Desenhos em `ferramentas/fontes/icones_figuras.txt`. Conferência de registro, tamanho e quadros: `python -B ferramentas/confere_icones.py` (70 registros, 0 erros).
