# AGOT Enhancement — CK2

Rework independente do mod "A Game of Thrones" 2.2 (AGOT) para Crusader Kings II. A base é o próprio AGOT; o CleanSlate não entra.

**Estado:** versão de desenvolvimento, não é um lançamento. A base é o AGOT 2.2, com correções e cortes listados no [CHANGELOG](CHANGELOG.md). As mudanças foram conferidas por script, mas ainda foram pouco testadas em jogo, e nada em multiplayer. Exige campanha nova. Dragões e bosques sagrados se acertam quando o tempo começa a andar, não com o jogo pausado no primeiro dia. Problemas conhecidos: [KNOWN_ISSUES](KNOWN_ISSUES.md).

## Estrutura

```
mod/
  AGOT Enhancement.mod     # descritor externo
  AGOT Enhancement/        # o mod
BASELINE_MANIFEST.json     # tamanho e SHA-256 de cada arquivo da base
AUDITORIA.md, auditoria/   # auditoria da base; auditoria/depois/ é o estado atual de develop
ferramentas/               # scripts de manifesto e auditoria
```

## Descritor

A cópia da Oficina não traz descritor. Os `replace_path` vieram do descritor original, `A Game of Thrones.mod`, que está na pasta de mods do jogo (não foram deduzidos). Mudaram nome, caminho e `user_dir`, e saiu `supported_checksums = { FYIO }`, que amarrava o mod a um checksum do jogo.

## Instalação

Copiar `AGOT Enhancement` e `AGOT Enhancement.mod`, de `mod/`, para a pasta `mod` do CK2 em Documentos. Não ativar junto com o AGOT original. Fazer backup dos saves antes.

A pasta `history/offmap_powers` do AGOT é vazia e o git não guarda pastas vazias: num clone novo ela não aparece. Não há arquivo perdido.

## Ramos

- `main`: o que foi publicado no GitHub.
- `develop` e a tag `v0.1.0` (base intacta do AGOT 2.2) existem só no repositório local.

O AGOT é de seus autores: ver [CREDITS](CREDITS.md). Este mod não é oficial nem tem ligação com a equipe do AGOT.
