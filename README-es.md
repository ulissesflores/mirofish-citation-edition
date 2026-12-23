<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-es-light.svg">
  <img src="assets/brand/banner-es-dark.svg" width="100%" alt="MiroFish Citation Edition: una edición no oficial hecha para citarse, con la autoría original de BaiFu (666ghj) y de los colaboradores del upstream">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-valid-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> Una edición no oficial de MiroFish hecha para citarse: el mismo software, con metadatos de cita, una versión archivada con DOI y documentación en siete idiomas.

**Languages:** [Hub](./README.md) | [English](./README-EN.md) | [Português do Brasil](./README-pt-BR.md) | [Italiano](./README-it.md) | **Español** | [עברית](./README-he.md) | [日本語](./README-ja.md) | [简体中文](./README-zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-es-light.svg">
  <img src="assets/brand/cards-es-dark.svg" width="100%" alt="Cuatro datos leídos del repositorio: 7 idiomas de documentación, la licencia AGPL-3.0 heredada del upstream, la versión v0.1.2 del upstream a la que se ancla la edición y el DOI de versión de Zenodo 10.5281/zenodo.19189253 para citar">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/cite-light.gif">
  <img src="assets/demo/cite-dark.gif" width="100%" alt="Terminal: uvx cffconvert --validate informa que los metadatos de cita son válidos para el esquema 1.2.0, y uvx cffconvert -f apalike imprime la cita APA con el DOI de Zenodo">
</picture></p>
<p align="center"><sub>Grabación del terminal desde la raíz del repositorio: se validan los metadatos de cita y se imprime la cita APA. Requiere <code>uv</code>; grabado con vhs desde <code>assets/demo/cite-*.tape</code>; el texto del terminal está en inglés.</sub></p>

## Qué es este repositorio

Este es un fork editorial y de archivo de **MiroFish**. El software es el del commit `1536a79` del upstream, sin cambios en el código: esta edición cambia solo documentación, metadatos, figuras y flujos del repositorio.

Existe para que un trabajo que usó MiroFish pueda citar una versión fija y archivada.

## Qué es MiroFish

Sus autores presentan MiroFish como un motor de predicción con muchos agentes e inteligencia de enjambre: recibe material del mundo real, construye un mundo simulado y deja que los agentes interactúen en él para escribir informes de escenarios. Esta edición no probó las predicciones.

## Cómo citar

Para citar exactamente esta edición archivada, use el DOI de la versión `10.5281/zenodo.19189253`:

> BaiFu. (2026). *MiroFish Citation Edition* (Version 0.1.2-citation.1) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.19189253

Autoría, diseño o implementación originales: cite o mencione también el repositorio upstream, <https://github.com/666ghj/MiroFish>.

El botón “Cite this repository” de GitHub lee [`CITATION.cff`](./CITATION.cff). BibTeX y otros casos están en la [guía de citación](./docs/CITATION-GUIDE-es.md).

## Autoría

La autoría del software sigue siendo de **BaiFu (GitHub: 666ghj)** y de los colaboradores del upstream. **Carlos Ulisses Flores** edita, traduce y mantiene esta edición de citación, y no es autor del software. El DOI identifica la versión archivada de este fork; no cambia quién escribió el software.

## Archivos añadidos en esta edición

- `CITATION.cff`, `codemeta.json`, `.zenodo.json`: metadatos de cita y de archivo
- `NOTICE*.md`: autoría y procedencia
- `docs/CITATION-GUIDE*.md`, `docs/FAQ*.md`, `CHANGELOG*.md`: guía, preguntas e historial
- `llms.txt`: un mapa breve del repositorio para modelos de lenguaje
- `_README.md`, `_README-EN.md`: los README originales del upstream
- `assets/`, `tests/`: las figuras, la grabación y una prueba

`codemeta.json`, `assets/` y `tests/` son posteriores a la versión archivada y no están en ella.

## Estado del repositorio

- Base del upstream: `v0.1.2` más el commit `1536a79`, que cambia solo un enlace del README
- Esta edición: `0.1.2-citation.1`, tag `v0.1.2-citation.1`
- Los manifiestos de paquete mantienen la versión del upstream, `0.1.0`
- Versión archivada: <https://doi.org/10.5281/zenodo.19189253>
- Licencia: AGPL-3.0, heredada del upstream; CC-BY-4.0 donde lo indique la cabecera del archivo

## Enlaces

- [Repositorio upstream](https://github.com/666ghj/MiroFish)
- [Página del proyecto](https://ulissesflores.com/es/repositorios/mirofish-citation-edition)
- [Guía de citación](./docs/CITATION-GUIDE-es.md)
- [Aviso de autoría](./NOTICE-es.md)
- [Preguntas frecuentes](./docs/FAQ-es.md)
- [llms.txt](./llms.txt)

---

Edición a cargo de **Carlos Ulisses Flores** · [ulissesflores.com](https://ulissesflores.com) · [ORCID](https://orcid.org/0000-0002-6034-7765)
