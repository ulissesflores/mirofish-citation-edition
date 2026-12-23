<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-it-light.svg">
  <img src="assets/brand/banner-it-dark.svg" width="100%" alt="MiroFish Citation Edition: un’edizione non ufficiale pensata per essere citata, con la paternità originale di BaiFu (666ghj) e dei collaboratori dell’upstream">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-valid-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> Un'edizione non ufficiale di MiroFish fatta per essere citata: lo stesso software, con metadati di citazione, una versione archiviata con DOI e documentazione in sette lingue.

**Languages:** [Hub](./README.md) | [English](./README-EN.md) | [Português do Brasil](./README-pt-BR.md) | **Italiano** | [Español](./README-es.md) | [עברית](./README-he.md) | [日本語](./README-ja.md) | [简体中文](./README-zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-it-light.svg">
  <img src="assets/brand/cards-it-dark.svg" width="100%" alt="Quattro fatti letti dal repository: 7 lingue di documentazione, la licenza AGPL-3.0 ereditata dall’upstream, la versione v0.1.2 dell’upstream a cui l’edizione è ancorata e il DOI di versione di Zenodo 10.5281/zenodo.19189253 da citare">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/cite-light.gif">
  <img src="assets/demo/cite-dark.gif" width="100%" alt="Terminale: uvx cffconvert --validate indica che i metadati di citazione sono validi per lo schema 1.2.0, e uvx cffconvert -f apalike stampa la citazione APA con il DOI di Zenodo">
</picture></p>
<p align="center"><sub>Registrazione del terminale dalla radice del repository: i metadati di citazione vengono validati e la citazione APA viene stampata. Richiede <code>uv</code>; registrato con vhs da <code>assets/demo/cite-*.tape</code>; il testo del terminale è in inglese.</sub></p>

## Che cos'è questo repository

Questo è un fork editoriale e di archivio di **MiroFish**. Il software è quello del commit `1536a79` dell'upstream, senza modifiche al codice: questa edizione cambia solo documentazione, metadati, figure e flussi del repository.

Esiste perché un lavoro che ha usato MiroFish possa citare una versione fissa e archiviata.

## Che cos'è MiroFish

I suoi autori presentano MiroFish come un motore di previsione con molti agenti e intelligenza di sciame: riceve materiale dal mondo reale, costruisce un mondo simulato e vi lascia interagire gli agenti per scrivere rapporti di scenario. Questa edizione non ha messo alla prova le previsioni.

## Come citare

Per citare esattamente questa edizione archiviata, usare il DOI della versione `10.5281/zenodo.19189253`:

> BaiFu. (2026). *MiroFish Citation Edition* (Version 0.1.2-citation.1) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.19189253

Paternità, progetto o implementazione originali: citare o menzionare anche il repository upstream, <https://github.com/666ghj/MiroFish>.

Il pulsante “Cite this repository” di GitHub legge [`CITATION.cff`](./CITATION.cff). BibTeX e altri casi sono nella [guida alla citazione](./docs/CITATION-GUIDE-it.md).

## Paternità

La paternità del software resta di **BaiFu (GitHub: 666ghj)** e dei collaboratori dell'upstream. **Carlos Ulisses Flores** cura, traduce e mantiene questa edizione per la citazione e non è autore del software. Il DOI identifica la versione archiviata di questo fork; non cambia chi ha scritto il software.

## File aggiunti in questa edizione

- `CITATION.cff`, `codemeta.json`, `.zenodo.json`: metadati di citazione e di archivio
- `NOTICE*.md`: paternità e provenienza
- `docs/CITATION-GUIDE*.md`, `docs/FAQ*.md`, `CHANGELOG*.md`: guida, domande e cronologia
- `llms.txt`: una breve mappa del repository per i modelli linguistici
- `_README.md`, `_README-EN.md`: i README originali dell'upstream
- `assets/`, `tests/`: le figure, la registrazione e un test

`codemeta.json`, `assets/` e `tests/` sono successivi alla versione archiviata e non ne fanno parte.

## Stato del repository

- Base upstream: `v0.1.2` più il commit `1536a79`, che cambia solo un link del README
- Questa edizione: `0.1.2-citation.1`, tag `v0.1.2-citation.1`
- I manifesti dei pacchetti mantengono la versione upstream, `0.1.0`
- Versione archiviata: <https://doi.org/10.5281/zenodo.19189253>
- Licenza: AGPL-3.0, ereditata dall'upstream; CC-BY-4.0 dove lo indica l'intestazione del file

## Collegamenti

- [Repository upstream](https://github.com/666ghj/MiroFish)
- [Pagina del progetto](https://ulissesflores.com/it/repositorios/mirofish-citation-edition)
- [Guida alla citazione](./docs/CITATION-GUIDE-it.md)
- [Avviso di paternità](./NOTICE-it.md)
- [Domande frequenti](./docs/FAQ-it.md)
- [llms.txt](./llms.txt)

---

A cura di **Carlos Ulisses Flores** · [ulissesflores.com](https://ulissesflores.com) · [ORCID](https://orcid.org/0000-0002-6034-7765)
