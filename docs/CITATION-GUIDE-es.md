# Guía de citación

**Languages:** [English](./CITATION-GUIDE.md) | [Português do Brasil](./CITATION-GUIDE-pt-BR.md) | [Italiano](./CITATION-GUIDE-it.md) | [Español](./CITATION-GUIDE-es.md) | [עברית](./CITATION-GUIDE-he.md) | [日本語](./CITATION-GUIDE-ja.md) | [简体中文](./CITATION-GUIDE-zh-CN.md)

Esta guía explica cómo citar este fork sin borrar la autoría original de MiroFish.

## Qué debe citarse

El objeto principal a citar en este repositorio es la release archivada de este fork una vez que Zenodo haya generado un DOI real. Antes de eso, el repositorio puede mostrar metadatos de citación en GitHub, pero el DOI placeholder no debe usarse en una publicación final.

## Cuándo citar esta edición de citación

- Cuando tu trabajo haya usado directamente esta edición editorial multilingüe.
- Cuando la reproducibilidad dependa exactamente de la release archivada de este fork.
- Cuando quieras una cita estable de software con DOI.

## Cuándo mencionar o citar el proyecto upstream

- Al discutir la autoría original.
- Al discutir la implementación original o la innovación original.
- Al comparar esta edición con el repositorio upstream.

## Cómo registrar el DOI emitido después de la primera release

- Crea la release en GitHub.
- Habilita el repositorio en Zenodo y archiva la release.
- Registra el DOI versionado emitido en la documentación de la rama principal y en los ejemplos humanos de citación.
- No crees una segunda release solo para incrustar el DOI en el artefacto ya archivado.

## Lógica de metadatos en este repositorio

- `CITATION.cff` está pensado para el renderizado de citas en GitHub.
- `.zenodo.json` está pensado para metadatos específicos de Zenodo y control de roles de contribución.
- La guía humana de citación vive en este documento y en los archivos README.

## Plantilla en estilo APA (inserta el DOI emitido tras la release)

BaiFu. (2026). *MiroFish Citation Edition* (Versión 0.1.2-citation.1) [Software]. Zenodo. https://doi.org/[inserta el DOI versionado emitido por Zenodo tras la primera release]

## Ejemplo BibTeX

```bibtex
@software{Baifu_MiroFish_Citation_Edition_2026,
  author  = {{BaiFu}},
  title   = {{MiroFish Citation Edition}},
  version = {0.1.2-citation.1},
  year    = {2026},
  url     = {https://github.com/ulissesflores/mirofish-citation-edition},
  doi     = {[inserta el DOI versionado emitido por Zenodo tras la primera release]},
  note    = {Fork multilingüe preparado para citación, curado por Ulisses Flores}
}
```

## Regla práctica

Cita el DOI del fork para la edición archivada exacta que usaste. Además, reconoce el repositorio upstream de MiroFish siempre que la autoría original o la implementación original sean relevantes.
