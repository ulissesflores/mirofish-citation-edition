# Guida alla citazione

**Languages:** [English](./CITATION-GUIDE.md) | [Português do Brasil](./CITATION-GUIDE-pt-BR.md) | [Italiano](./CITATION-GUIDE-it.md) | [Español](./CITATION-GUIDE-es.md) | [עברית](./CITATION-GUIDE-he.md) | [日本語](./CITATION-GUIDE-ja.md) | [简体中文](./CITATION-GUIDE-zh-CN.md)

Questa guida spiega come citare questo fork senza cancellare la paternità originale di MiroFish.

## Che cosa deve essere citato

L’oggetto primario da citare in questo repository è la release archiviata di questo fork una volta che Zenodo ha generato un DOI reale. Prima di allora il repository può mostrare metadati di citazione su GitHub, ma il DOI placeholder non deve essere usato in una pubblicazione finale.

## Quando citare questa edizione per la citazione

- Quando il tuo lavoro ha utilizzato direttamente questa edizione editoriale multilingue.
- Quando la riproducibilità dipende esattamente dalla release archiviata di questo fork.
- Quando desideri una citazione stabile del software con DOI.

## Quando menzionare o citare il progetto upstream

- Quando discuti l’autorialità originaria.
- Quando discuti l’implementazione originale o l’innovazione originale.
- Quando confronti questa edizione con il repository upstream.

## Come registrare il DOI emesso dopo la prima release

- Crea la release su GitHub.
- Abilita il repository in Zenodo e archivia la release.
- Registra il DOI versionato emesso nella documentazione del branch principale e negli esempi umani di citazione.
- Non creare una seconda release solo per incorporare il DOI nell’artefatto già archiviato.

## Logica dei metadati in questo repository

- `CITATION.cff` è pensato per la resa della citazione in GitHub.
- `.zenodo.json` è pensato per i metadati specifici di Zenodo e il controllo dei ruoli dei contributori.
- La guida umana alla citazione vive in questo documento e nei file README.

## Modello in stile APA (inserisci il DOI emesso dopo la release)

BaiFu. (2026). *MiroFish Citation Edition* (Versione 0.1.2-citation.1) [Software]. Zenodo. https://doi.org/[inserisci il DOI versionato emesso da Zenodo dopo la prima release]

## Esempio BibTeX

```bibtex
@software{Baifu_MiroFish_Citation_Edition_2026,
  author  = {{BaiFu}},
  title   = {{MiroFish Citation Edition}},
  version = {0.1.2-citation.1},
  year    = {2026},
  url     = {https://github.com/ulissesflores/mirofish-citation-edition},
  doi     = {[inserisci il DOI versionato emesso da Zenodo dopo la prima release]},
  note    = {Fork multilingue pronto per la citazione, curato da Ulisses Flores}
}
```

## Regola pratica

Cita il DOI del fork per l’esatta edizione archiviata che hai usato. Inoltre, riconosci il repository upstream di MiroFish ogni volta che contano l’autorialità originaria o l’implementazione originale.
