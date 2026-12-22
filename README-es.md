<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-es-light.svg">
  <img src="assets/brand/banner-es-dark.svg" width="100%" alt="MiroFish Citation Edition: una edición no oficial hecha para citarse, con la autoría original de BaiFu (666ghj) y de los colaboradores del upstream">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-ready-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> Fork no oficial, multilingüe y preparado para citación científica de MiroFish, orientado a citación de software, archivado en Zenodo y máxima claridad de descubrimiento.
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

Este repositorio es un fork editorial y archivístico de **MiroFish**. Está diseñado para que el software sea más fácil de citar, más fácil de encontrar y más fácil de entender en varios idiomas. Conserva la licencia y la procedencia del upstream, al mismo tiempo que añade metadatos de citación, metadatos listos para Zenodo, documentación multilingüe, avisos de procedencia, FAQ y un manifiesto `llms.txt`.

## Qué es MiroFish

MiroFish es presentado por el proyecto upstream como un motor predictivo multiagente y de inteligencia de enjambre. Toma material semilla del mundo real, construye un mundo digital paralelo de alta fidelidad y permite que grandes cantidades de agentes interactúen, evolucionen y generen informes de escenario.

## Por qué existe esta edición de citación

- Habilitar citación nativa en GitHub mediante `CITATION.cff`.
- Preparar el repositorio para la generación de DOI en Zenodo mediante `.zenodo.json`.
- Reducir barreras lingüísticas con documentación curada en varios idiomas.
- Mejorar el descubrimiento en buscadores, answer engines y LLM mediante encabezados explícitos, nombres de entidades y contenido tipo FAQ.
- Declarar con claridad autoría, procedencia y alcance editorial, evitando que el fork parezca la autoría original.
- Anclar una edición estable y citable en la línea de release upstream **v0.1.2** y en el estado actual de este fork.

## Política de autoría y crédito

La autoría original del software permanece en **BaiFu (GitHub: 666ghj)** y en los contribuidores upstream. **Ulisses Flores** aparece aquí como curador/editor/traductor/mantenedor de esta edición de citación, y no como autor originario del software base. Cualquier DOI generado para este fork identifica la release archivada de esta edición derivada; no reescribe la autoría original.

## Alcance de este fork

- Documentación editorial multilingüe.
- Metadatos de citación legibles por GitHub y Zenodo.
- Declaraciones claras de procedencia y atribución.
- FAQ amigable para buscadores y mapa del repositorio amigable para LLM.
- Convenciones de release y changelog para citación estable.
- Posibles mejoras futuras de empaquetado o editoriales, siempre registradas de forma explícita.

## Flujo recomendado de citación

- Usa la caja “Cite this repository” de GitHub cuando `CITATION.cff` esté activo.
- Usa el DOI versionado `10.5281/zenodo.19189253` al citar esta edición archivada.
- Cita la release archivada del fork cuando necesites señalar exactamente la edición multilingüe utilizada en tu trabajo.
- Menciona o cita además el repositorio upstream de MiroFish cuando discutas la autoría original, la implementación original o la innovación del proyecto de origen.

## Archivos añadidos en esta edición

- `CITATION.cff` — metadatos de citación para GitHub.
- `.zenodo.json` — metadatos específicos de Zenodo para archivado.
- `NOTICE*.md` — autoría, procedencia y ética de citación.
- `CHANGELOG*.md` — historial editorial transparente.
- `docs/CITATION-GUIDE*.md` — guía humana de citación.
- `docs/FAQ*.md` — documentación de preguntas y respuestas amigable para buscadores.
- `llms.txt` — mapa del repositorio orientado a LLM.

## Diseño de descubrimiento para SEO / GEO / LLM

La documentación utiliza de forma deliberada nombres de entidades explícitos, preguntas de estilo buscador, resúmenes en lenguaje claro, etiquetas estables de versión y metadatos legibles por máquina. Esto mejora el descubrimiento en buscadores clásicos, motores de respuesta y modelos de lenguaje sin crear falsas afirmaciones de autoría u oficialidad.

## Temas sugeridos para GitHub

`mirofish, multi-agent-systems, swarm-intelligence, research-software, software-citation, zenodo, multilingual-documentation, llms-txt, agpl, scientific-citation`

## Estado del repositorio

- Proyecto upstream: `https://github.com/666ghj/MiroFish`
- Ancla de release upstream: `v0.1.2`
- Commit upstream adicional incluido después de `v0.1.2`: `1536a79`
- Versión de la edición de citación: `0.1.2-citation.1`
- Tag de release: `v0.1.2-citation.1`
- Versiones internas de manifests de paquete preservadas del upstream: `0.1.0`
- DOI versionado: `10.5281/zenodo.19189253`
- Registro en Zenodo: `https://zenodo.org/records/19189253`
- Licencia preservada del upstream: AGPL-3.0

## Enlaces rápidos

- [Repositorio upstream](https://github.com/666ghj/MiroFish)
- [Guía de citación](./docs/CITATION-GUIDE-es.md)
- [Aviso de procedencia](./NOTICE-es.md)
- [FAQ](./docs/FAQ-es.md)
- [llms.txt](./llms.txt)
