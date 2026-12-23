<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-light.svg">
  <img src="assets/brand/banner-dark.svg" width="100%" alt="MiroFish Citation Edition: an unofficial edition made to be cited, with the original authorship kept with BaiFu (666ghj) and the upstream contributors">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-valid-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> An unofficial edition of MiroFish made to be cited: the same software, with citation metadata, an archived release with a DOI and documentation in seven languages.

**Languages:** **Hub** | [English](./README-EN.md) | [Português do Brasil](./README-pt-BR.md) | [Italiano](./README-it.md) | [Español](./README-es.md) | [עברית](./README-he.md) | [日本語](./README-ja.md) | [简体中文](./README-zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-light.svg">
  <img src="assets/brand/cards-dark.svg" width="100%" alt="Four facts read from the repository: 7 documentation languages, the AGPL-3.0 licence kept from upstream, the upstream release v0.1.2 the edition is anchored to, and the Zenodo version DOI 10.5281/zenodo.19189253 to cite">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/cite-light.gif">
  <img src="assets/demo/cite-dark.gif" width="100%" alt="Terminal: uvx cffconvert --validate reports the citation metadata valid for schema 1.2.0, and uvx cffconvert -f apalike prints the APA citation with the Zenodo DOI">
</picture></p>
<p align="center"><sub>Terminal recording from the repository root: the citation metadata is validated and the APA citation is printed. Needs <code>uv</code>; recorded with vhs from <code>assets/demo/cite-*.tape</code>.</sub></p>

## What this repository is

This is an editorial and archival fork of **MiroFish**. The software is the one at upstream commit `1536a79`, with no change to its code: this edition changes only documentation, metadata, pictures and repository workflows.

It exists so that a work that used MiroFish can cite one fixed, archived version.

## What MiroFish is

Its authors present MiroFish as a prediction engine with many agents and swarm intelligence: it takes material from the real world, builds a simulated world and lets agents interact in it to write scenario reports. This edition did not test the predictions.

## How to cite

To cite this exact archived edition, use the version DOI `10.5281/zenodo.19189253`:

> BaiFu. (2026). *MiroFish Citation Edition* (Version 0.1.2-citation.1) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.19189253

Original authorship, design or implementation: cite or mention the upstream repository too, <https://github.com/666ghj/MiroFish>.

GitHub's “Cite this repository” button reads [`CITATION.cff`](./CITATION.cff). BibTeX and more cases are in the [citation guide](./docs/CITATION-GUIDE.md).

## Authorship

The authorship of the software remains with **BaiFu (GitHub: 666ghj)** and the upstream contributors. **Carlos Ulisses Flores** edits, translates and maintains this citation edition, and is not an author of the core software. The DOI identifies the archived release of this fork; it does not change who wrote the software.

## Files added in this edition

- `CITATION.cff`, `codemeta.json`, `.zenodo.json`: citation and archive metadata
- `NOTICE*.md`: authorship and provenance
- `docs/CITATION-GUIDE*.md`, `docs/FAQ*.md`, `CHANGELOG*.md`: guide, questions and history
- `llms.txt`: a short map of the repository for language models
- `_README.md`, `_README-EN.md`: the original upstream READMEs
- `assets/`, `tests/`: the pictures, the recording and a test

`codemeta.json`, `assets/` and `tests/` came after the archived release and are not in it.

## Repository status

- Upstream base: `v0.1.2` plus commit `1536a79`, which changes only a link in the README
- This edition: `0.1.2-citation.1`, tag `v0.1.2-citation.1`
- Package manifests keep the upstream version, `0.1.0`
- Archived release: <https://doi.org/10.5281/zenodo.19189253>
- Licence: AGPL-3.0, kept from upstream; CC-BY-4.0 where a file header says so

## Links

- [Upstream repository](https://github.com/666ghj/MiroFish)
- [Project page](https://ulissesflores.com/en/repositorios/mirofish-citation-edition)
- [Citation guide](./docs/CITATION-GUIDE.md)
- [Notice](./NOTICE.md)
- [FAQ](./docs/FAQ.md)
- [llms.txt](./llms.txt)

---

Curated by **Carlos Ulisses Flores** · [ulissesflores.com](https://ulissesflores.com) · [ORCID](https://orcid.org/0000-0002-6034-7765)
