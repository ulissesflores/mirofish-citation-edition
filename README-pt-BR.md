<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-pt-BR-light.svg">
  <img src="assets/brand/banner-pt-BR-dark.svg" width="100%" alt="MiroFish Citation Edition: uma edição não oficial feita para ser citada, com a autoria original mantida com BaiFu (666ghj) e os colaboradores do upstream">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-valid-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> Uma edição não oficial do MiroFish feita para ser citada: o mesmo software, com metadados de citação, uma versão arquivada com DOI e documentação em sete idiomas.

**Languages:** [Hub](./README.md) | [English](./README-EN.md) | **Português do Brasil** | [Italiano](./README-it.md) | [Español](./README-es.md) | [עברית](./README-he.md) | [日本語](./README-ja.md) | [简体中文](./README-zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-pt-BR-light.svg">
  <img src="assets/brand/cards-pt-BR-dark.svg" width="100%" alt="Quatro fatos lidos do repositório: 7 idiomas de documentação, a licença AGPL-3.0 mantida do upstream, a versão v0.1.2 do upstream em que a edição se ancora e o DOI de versão do Zenodo 10.5281/zenodo.19189253 a citar">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/cite-light.gif">
  <img src="assets/demo/cite-dark.gif" width="100%" alt="Terminal: uvx cffconvert --validate informa que os metadados de citação são válidos para o esquema 1.2.0, e uvx cffconvert -f apalike imprime a citação APA com o DOI do Zenodo">
</picture></p>
<p align="center"><sub>Gravação do terminal a partir da raiz do repositório: os metadados de citação são validados e a citação APA é impressa. Precisa do <code>uv</code>; gravado com vhs a partir de <code>assets/demo/cite-*.tape</code>; o texto do terminal está em inglês.</sub></p>

## O que é este repositório

Este é um fork editorial e de arquivo do **MiroFish**. O software é o do commit `1536a79` do upstream, sem mudança no código: esta edição altera só documentação, metadados, figuras e fluxos do repositório.

Ela existe para que um trabalho que usou o MiroFish possa citar uma versão fixa e arquivada.

## O que é o MiroFish

Seus autores apresentam o MiroFish como um motor de previsão com muitos agentes e inteligência de enxame: ele recebe material do mundo real, constrói um mundo simulado e deixa agentes interagirem nele para escrever relatórios de cenário. Esta edição não testou as previsões.

## Como citar

Para citar exatamente esta edição arquivada, use o DOI da versão `10.5281/zenodo.19189253`:

> BaiFu. (2026). *MiroFish Citation Edition* (Version 0.1.2-citation.1) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.19189253

Autoria, projeto ou implementação originais: cite ou mencione também o repositório upstream, <https://github.com/666ghj/MiroFish>.

O botão “Cite this repository” do GitHub lê o [`CITATION.cff`](./CITATION.cff). BibTeX e outros casos estão no [guia de citação](./docs/CITATION-GUIDE-pt-BR.md).

## Autoria

A autoria do software continua com **BaiFu (GitHub: 666ghj)** e os colaboradores do upstream. **Carlos Ulisses Flores** edita, traduz e mantém esta edição de citação, e não é autor do software. O DOI identifica a versão arquivada deste fork; não muda quem escreveu o software.

## Arquivos adicionados nesta edição

- `CITATION.cff`, `codemeta.json`, `.zenodo.json`: metadados de citação e de arquivo
- `NOTICE*.md`: autoria e proveniência
- `docs/CITATION-GUIDE*.md`, `docs/FAQ*.md`, `CHANGELOG*.md`: guia, perguntas e histórico
- `llms.txt`: um mapa curto do repositório para modelos de linguagem
- `_README.md`, `_README-EN.md`: os READMEs originais do upstream
- `assets/`, `tests/`: as figuras, a gravação e um teste

`codemeta.json`, `assets/` e `tests/` são posteriores à versão arquivada e não estão nela.

## Situação do repositório

- Base do upstream: `v0.1.2` mais o commit `1536a79`, que muda só um link do README
- Esta edição: `0.1.2-citation.1`, tag `v0.1.2-citation.1`
- Os manifestos de pacote mantêm a versão do upstream, `0.1.0`
- Versão arquivada: <https://doi.org/10.5281/zenodo.19189253>
- Licença: AGPL-3.0, mantida do upstream; CC-BY-4.0 onde o cabeçalho do arquivo indicar

## Links

- [Repositório upstream](https://github.com/666ghj/MiroFish)
- [Página do projeto](https://ulissesflores.com/repositorios/mirofish-citation-edition)
- [Guia de citação](./docs/CITATION-GUIDE-pt-BR.md)
- [Aviso de autoria](./NOTICE-pt-BR.md)
- [Perguntas frequentes](./docs/FAQ-pt-BR.md)
- [llms.txt](./llms.txt)

---

Curadoria de **Carlos Ulisses Flores** · [ulissesflores.com](https://ulissesflores.com) · [ORCID](https://orcid.org/0000-0002-6034-7765)
