<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-ja-light.svg">
  <img src="assets/brand/banner-ja-dark.svg" width="100%" alt="MiroFish Citation Edition: 引用されるための非公式版。原著作者は BaiFu (666ghj) と上流の貢献者に帰属します">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-ready-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> MiroFish のための非公式・多言語・学術引用対応 fork。ソフトウェア引用、Zenodo アーカイブ、検索・LLM での高い可読性を目的としています。
**Languages:** [Hub](./README.md) | [English](./README-EN.md) | [Português do Brasil](./README-pt-BR.md) | [Italiano](./README-it.md) | [Español](./README-es.md) | [עברית](./README-he.md) | **日本語** | [简体中文](./README-zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-ja-light.svg">
  <img src="assets/brand/cards-ja-dark.svg" width="100%" alt="リポジトリから読み取った4つの事実：ドキュメント7言語、上流から継承した AGPL-3.0、この版が基準とする上流リリース v0.1.2、引用に使う Zenodo のバージョン DOI 10.5281/zenodo.19189253">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/cite-light.gif">
  <img src="assets/demo/cite-dark.gif" width="100%" alt="ターミナル：uvx cffconvert --validate が引用メタデータをスキーマ 1.2.0 で有効と報告し、uvx cffconvert -f apalike が Zenodo の DOI 付きの APA 形式の引用を出力する">
</picture></p>
<p align="center"><sub>リポジトリのルートでのターミナル録画：引用メタデータを検証し、APA 形式の引用を出力します。<code>uv</code> が必要です。vhs で <code>assets/demo/cite-*.tape</code> から録画しました。ターミナルの文字は英語です。</sub></p>


## このリポジトリとは何か

このリポジトリは **MiroFish** の編集・アーカイブ目的の fork です。ソフトウェアを引用しやすくし、見つけやすくし、複数言語で理解しやすくするために設計されています。upstream のライセンスと来歴を保持しつつ、引用メタデータ、Zenodo 向けメタデータ、多言語ドキュメント、来歴通知、FAQ、`llms.txt` マニフェストを追加します。

## MiroFish とは何か

MiroFish は upstream プロジェクトにより、多数のエージェントを用いる予測エンジンおよび群知能システムとして説明されています。現実世界のシード情報を受け取り、高忠実度の並行デジタル世界を構築し、多数のエージェントが相互作用・進化し、シナリオ報告を生成します。

## なぜこの引用版が存在するのか

- `CITATION.cff` により GitHub ネイティブのソフトウェア引用を有効にするため。
- `.zenodo.json` により Zenodo DOI 付与の準備をするため。
- 複数言語のキュレーション文書で言語障壁を下げるため。
- 明示的な見出し、エンティティ名、FAQ 形式の内容によって検索・answer engine・LLM の発見性を高めるため。
- 著者性、来歴、編集範囲を明確にし、fork が原著者であるかのように誤解されないようにするため。
- 安定して引用可能な版を upstream **v0.1.2** の release 系統と、この fork の現在の状態に結び付けるため。

## 著者性とクレジット方針

元のソフトウェア著者性は **BaiFu (GitHub: 666ghj)** と upstream の貢献者に残ります。**Ulisses Flores** はこの引用版のキュレーター／編集者／翻訳者／メンテナとして位置づけられ、コアソフトウェアの原著者ではありません。この fork に対して発行される DOI は、この派生版のアーカイブ済みリリースを識別するものであり、元の著者性を書き換えるものではありません。

## この fork の範囲

- 多言語の編集ドキュメント。
- GitHub と Zenodo 用の機械可読な引用メタデータ。
- 明確な来歴と帰属の記述。
- 検索に強い FAQ と LLM 向けリポジトリマップ。
- 安定した引用のための release / changelog 規約。
- 将来のパッケージングまたは編集上の改善の可能性。ただし必ず明示的に記録します。

## 推奨される引用ワークフロー

- `CITATION.cff` が有効になったら GitHub の “Cite this repository” を使用してください。
- このアーカイブ済み版を引用する際は、version DOI `10.5281/zenodo.19189253` を使用してください。
- 研究で実際に使用した多言語引用版を正確に示したい場合は、この fork のアーカイブ済み release を引用してください。
- 元の著者性、元実装、upstream 側の革新について述べる場合は、MiroFish の upstream リポジトリにも言及または追加引用してください。

## この版で追加されたファイル

- `CITATION.cff` — GitHub 用引用メタデータ。
- `.zenodo.json` — Zenodo 用アーカイブメタデータ。
- `NOTICE*.md` — 著者性、来歴、引用倫理。
- `CHANGELOG*.md` — 透明な編集履歴。
- `docs/CITATION-GUIDE*.md` — 人間向け引用ガイド。
- `docs/FAQ*.md` — 検索に強い Q&A ドキュメント。
- `llms.txt` — LLM 向けリポジトリマップ。

## SEO / GEO / LLM のための発見性設計

このドキュメントは、明示的なエンティティ名、検索風の質問、平易な要約、安定した版ラベル、機械可読メタデータを意図的に使用しています。これにより、古典的検索、answer engine、言語モデルにおける発見性と grounding が向上し、著者性や公式性についての誤解を避けます。

## 推奨 GitHub トピック

`mirofish, multi-agent-systems, swarm-intelligence, research-software, software-citation, zenodo, multilingual-documentation, llms-txt, agpl, scientific-citation`

## リポジトリの状態

- upstream プロジェクト: `https://github.com/666ghj/MiroFish`
- upstream release アンカー: `v0.1.2`
- `v0.1.2` 後に含まれている追加 upstream commit: `1536a79`
- 引用版バージョン: `0.1.2-citation.1`
- release タグ: `v0.1.2-citation.1`
- upstream から保持している内部パッケージ manifest バージョン: `0.1.0`
- version DOI: `10.5281/zenodo.19189253`
- Zenodo record: `https://zenodo.org/records/19189253`
- upstream から保持されるライセンス: AGPL-3.0

## クイックリンク

- [upstream リポジトリ](https://github.com/666ghj/MiroFish)
- [引用ガイド](./docs/CITATION-GUIDE-ja.md)
- [来歴通知](./NOTICE-ja.md)
- [FAQ](./docs/FAQ-ja.md)
- [llms.txt](./llms.txt)
