# Guia de Citação

**Languages:** [English](./CITATION-GUIDE.md) | [Português do Brasil](./CITATION-GUIDE-pt-BR.md) | [Italiano](./CITATION-GUIDE-it.md) | [Español](./CITATION-GUIDE-es.md) | [עברית](./CITATION-GUIDE-he.md) | [日本語](./CITATION-GUIDE-ja.md) | [简体中文](./CITATION-GUIDE-zh-CN.md)

Este guia explica como citar este fork sem apagar a autoria original do MiroFish.

## O que deve ser citado

O objeto citável principal neste repositório é a release arquivada deste fork assim que o Zenodo gerar um DOI real. Antes disso, o repositório pode exibir metadados de citação no GitHub, mas nenhuma publicação final deve citar um DOI ainda não emitido.

## Quando citar esta edição de citação

- Quando o seu trabalho usou diretamente esta edição editorial multilíngue.
- Quando a reprodutibilidade depende exatamente da release arquivada deste fork.
- Quando você quer uma referência estável com DOI de software.

## Quando mencionar ou citar o projeto upstream

- Ao discutir autoria original.
- Ao discutir a implementação original ou a inovação original.
- Ao comparar esta edição de citação com o repositório upstream.

## Como registrar o DOI emitido após a primeira release

- Crie a release no GitHub.
- Habilite o repositório no Zenodo e arquive a release.
- Registre o DOI versionado emitido na documentação do branch principal e nos exemplos humanos de citação.
- Não crie uma segunda release apenas para embutir o DOI no artefato já arquivado.

## Lógica de metadados neste repositório

- `CITATION.cff` foi pensado para a renderização de citação no GitHub.
- `.zenodo.json` foi pensado para metadados específicos do Zenodo e controle de papéis de contribuição.
- A versão da edição de citação identifica a release arquivada do repositório; os manifests internos de pacote preservam as versões do software upstream quando não há mudança técnica.
- A orientação humana de citação está neste documento e nos arquivos README.

## Modelo em estilo APA (insira o DOI emitido após a release)

BaiFu. (2026). *MiroFish Citation Edition* (Versão 0.1.2-citation.1) [Software]. Zenodo. https://doi.org/[insira o DOI versionado emitido pelo Zenodo após a primeira release]

## Exemplo BibTeX

```bibtex
@software{Baifu_MiroFish_Citation_Edition_2026,
  author  = {{BaiFu}},
  title   = {{MiroFish Citation Edition}},
  version = {0.1.2-citation.1},
  year    = {2026},
  url     = {https://github.com/ulissesflores/mirofish-citation-edition},
  doi     = {[insira o DOI versionado emitido pelo Zenodo após a primeira release]},
  note    = {Fork multilíngue preparado para citação, com curadoria de Ulisses Flores}
}
```

## Regra prática

Cite o DOI do fork para a edição arquivada exata que você usou. Além disso, reconheça o repositório upstream do MiroFish sempre que autoria original ou implementação original forem relevantes.
