<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-pt-BR-light.svg">
  <img src="assets/brand/banner-pt-BR-dark.svg" width="100%" alt="MiroFish Citation Edition: uma edição não oficial feita para ser citada, com a autoria original mantida com BaiFu (666ghj) e os colaboradores do upstream">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-ready-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> Fork não oficial, multilíngue e preparado para citação científica do MiroFish, com foco em citação de software, arquivamento no Zenodo e alta clareza de descoberta.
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


## O que este repositório é

Este repositório é um fork editorial e arquivístico do **MiroFish**. Ele foi desenhado para tornar o software mais fácil de citar, mais fácil de encontrar e mais fácil de entender em vários idiomas. Preserva a licença e a proveniência do upstream, ao mesmo tempo em que adiciona metadados de citação, metadados prontos para Zenodo, documentação multilíngue, avisos de proveniência, FAQ e um manifesto `llms.txt`.

## O que é o MiroFish

O MiroFish é apresentado pelo projeto upstream como um motor de previsão com múltiplos agentes e inteligência de enxame. Ele recebe material-semente do mundo real, constrói um mundo digital paralelo de alta fidelidade e permite que grandes quantidades de agentes interajam, evoluam e gerem relatórios de cenário.

## Por que esta edição de citação existe

- Habilitar citação nativa no GitHub por meio de `CITATION.cff`.
- Preparar o repositório para geração de DOI no Zenodo por meio de `.zenodo.json`.
- Reduzir barreiras linguísticas com documentação curada em vários idiomas.
- Melhorar descoberta em busca, answer engines e LLMs com headings explícitos, entidades nomeadas e conteúdo em formato de FAQ.
- Declarar autoria, proveniência e escopo editorial com clareza, sem dar a entender que o fork é a autoria original.
- Ancorar uma edição estável e citável na linha de release upstream **v0.1.2** e no estado atual deste fork.

## Política de autoria e crédito

A autoria original do software permanece com **BaiFu (GitHub: 666ghj)** e os contribuidores do upstream. **Ulisses Flores** aparece aqui como curador/editor/tradutor/mantenedor desta edição de citação, e não como autor originário do software-base. Qualquer DOI emitido para este fork identifica a release arquivada desta edição derivada; ele não reescreve a autoria original.

## Escopo deste fork

- Documentação editorial multilíngue.
- Metadados de citação legíveis por máquina para GitHub e Zenodo.
- Declarações claras de proveniência e atribuição.
- FAQ amigável para busca e mapa do repositório amigável para LLMs.
- Convenções de release e changelog para citação estável.
- Possíveis melhorias futuras de empacotamento ou editoriais, sempre registradas explicitamente.

## Fluxo recomendado de citação

- Use a caixa “Cite this repository” do GitHub quando o `CITATION.cff` estiver ativo.
- Use o DOI versionado `10.5281/zenodo.19189253` ao citar esta edição arquivada.
- Cite a release arquivada do fork quando você precisar indicar exatamente a edição multilíngue usada no seu trabalho.
- Mencione ou cite adicionalmente o repositório upstream do MiroFish quando estiver discutindo autoria original, implementação original ou inovação do projeto de origem.

## Arquivos adicionados nesta edição

- `CITATION.cff` — metadados de citação para o GitHub.
- `.zenodo.json` — metadados específicos do Zenodo para arquivamento.
- `NOTICE*.md` — autoria, proveniência e ética de citação.
- `CHANGELOG*.md` — histórico editorial transparente.
- `docs/CITATION-GUIDE*.md` — orientação humana de citação.
- `docs/FAQ*.md` — documentação em perguntas e respostas amigável para busca.
- `llms.txt` — mapa do repositório voltado a LLMs.

## Estratégia de descoberta

A documentação usa deliberadamente nomes de entidades explícitos, perguntas em estilo de busca, resumos em linguagem simples, rótulos estáveis de versão e metadados legíveis por máquina. Isso melhora a descoberta por buscadores clássicos, motores de resposta e modelos de linguagem sem criar falsa impressão de autoria ou oficialidade.

## Tópicos sugeridos para o GitHub

`mirofish, multi-agent-systems, swarm-intelligence, research-software, software-citation, zenodo, multilingual-documentation, llms-txt, agpl, scientific-citation`

## Status do repositório

- Projeto upstream: `https://github.com/666ghj/MiroFish`
- Âncora de release upstream: `v0.1.2`
- Commit upstream adicional incluído após `v0.1.2`: `1536a79`
- Versão da edição de citação: `0.1.2-citation.1`
- Tag de release: `v0.1.2-citation.1`
- Versões internas de manifests de pacote preservadas do upstream: `0.1.0`
- DOI versionado: `10.5281/zenodo.19189253`
- Registro no Zenodo: `https://zenodo.org/records/19189253`
- Licença preservada do upstream: AGPL-3.0

## Links rápidos

- [Repositório upstream](https://github.com/666ghj/MiroFish)
- [Guia de citação](./docs/CITATION-GUIDE-pt-BR.md)
- [Aviso de proveniência](./NOTICE-pt-BR.md)
- [FAQ](./docs/FAQ-pt-BR.md)
- [llms.txt](./llms.txt)
