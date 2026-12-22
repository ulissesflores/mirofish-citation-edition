<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Como contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Obrigado por dar uma olhada. Este repositório é uma edição de citação multilíngue, não oficial, do motor de previsão multiagente MiroFish, derivada do projeto original (`666ghj/MiroFish`) sob a GNU Affero General Public License v3.0.

## Onde vai cada mudança

- Um problema no próprio motor (um bug, uma funcionalidade, uma falha de segurança no código original): relate no projeto original. Esta edição não altera o comportamento do motor.
- Um problema no que esta edição acrescenta (os metadados de citação, a documentação traduzida, a atribuição em `NOTICE.md`, o build do contêiner): abra uma issue ou um pull request aqui.

## Configuração

```bash
npm run setup:all
npm run dev
```

## Regras

1. **Mantenha a licença e os avisos do projeto original.** `LICENSE` (AGPL-3.0) e a atribuição em `NOTICE.md` devem permanecer intactos; uma mudança que os remova ou enfraqueça não é aceita.
2. **Nunca altere diretamente o release arquivado.** A tag `v0.1.2-citation.1` e seu registro de DOI são fixos; uma correção vai em um novo release.
3. **Mantenha `CITATION.cff` e `.zenodo.json` consistentes** entre si e com o README.
4. **Sem dados privados.** Sem caminhos pessoais, tokens ou endereços de e-mail privados.

## Pull requests

Descreva o que mudou e por quê em poucas linhas. Mantenha os commits pequenos; as mensagens de commit são em inglês, no imperativo, com título de no máximo 50 caracteres. As mudanças chegam à `main` somente por meio de um pull request que passe nas verificações do CI.

Ao contribuir, você concorda que sua contribuição seja licenciada sob AGPL-3.0, conforme indicado em `LICENSE`.

## Segurança

Relate vulnerabilidades no código desta edição de forma privada; veja `SECURITY.md`. Vulnerabilidades no motor original devem ir para o projeto original.

A participação segue o [Código de Conduta](../../CODE_OF_CONDUCT.md).
