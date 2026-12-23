<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-ja-light.svg">
  <img src="assets/brand/banner-ja-dark.svg" width="100%" alt="MiroFish Citation Edition: 引用されるための非公式版。原著作者は引き続き BaiFu (666ghj) と上流の貢献者です">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-valid-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> 引用されるために作られた MiroFish の非公式版です。ソフトウェアは同じで、引用メタデータ、DOI 付きで保存されたリリース、7 言語のドキュメントを加えています。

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

## このリポジトリについて

これは **MiroFish** の編集・保存用の fork です。ソフトウェアは上流のコミット `1536a79` のもので、コードに変更はありません。この版が変更したのは、ドキュメント、メタデータ、図、リポジトリのワークフローだけです。

MiroFish を使った研究が、固定され保存された一つの版を引用できるようにするためのものです。

## MiroFish について

MiroFish の著者は、これを多数のエージェントと群知能による予測エンジンと説明しています。現実世界の素材を受け取り、模擬世界を作り、その中でエージェントを相互作用させてシナリオ報告書を書かせます。この版では予測の検証は行っていません。

## 引用の方法

この保存版そのものを引用するには、バージョン DOI `10.5281/zenodo.19189253` を使ってください。

> BaiFu. (2026). *MiroFish Citation Edition* (Version 0.1.2-citation.1) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.19189253

原著者、設計、実装に触れる場合は、上流リポジトリ <https://github.com/666ghj/MiroFish> も引用または言及してください。

GitHub の「Cite this repository」ボタンは [`CITATION.cff`](./CITATION.cff) を読み取ります。BibTeX とその他の場合は[引用ガイド](./docs/CITATION-GUIDE-ja.md)にあります。

## 著者

ソフトウェアの著者は、引き続き **BaiFu (GitHub: 666ghj)** と上流の貢献者です。**Carlos Ulisses Flores** はこの引用版の編集、翻訳、保守を担当しており、ソフトウェアの著者ではありません。DOI はこの fork の保存されたリリースを示すもので、ソフトウェアの著者を変えるものではありません。

## この版で追加したファイル

- `CITATION.cff`、`codemeta.json`、`.zenodo.json`：引用と保存のメタデータ
- `NOTICE*.md`：著者と来歴
- `docs/CITATION-GUIDE*.md`、`docs/FAQ*.md`、`CHANGELOG*.md`：ガイド、質問、履歴
- `llms.txt`：言語モデル向けの短いリポジトリ案内
- `_README.md`、`_README-EN.md`：上流の元の README
- `assets/`、`tests/`：図、録画、テスト

`codemeta.json`、`assets/`、`tests/` は保存されたリリースの後に追加したもので、そのリリースには含まれていません。

## リポジトリの状態

- 上流の基準：`v0.1.2` とコミット `1536a79`（README のリンクだけを変更）
- この版：`0.1.2-citation.1`、タグ `v0.1.2-citation.1`
- パッケージのマニフェストは上流のバージョン `0.1.0` のまま
- 保存されたリリース：<https://doi.org/10.5281/zenodo.19189253>
- ライセンス：AGPL-3.0（上流から継承）。ヘッダーに記載があるファイルは CC-BY-4.0

## リンク

- [上流リポジトリ](https://github.com/666ghj/MiroFish)
- [プロジェクトページ（英語）](https://ulissesflores.com/en/repositorios/mirofish-citation-edition)
- [引用ガイド](./docs/CITATION-GUIDE-ja.md)
- [著者に関する告知](./NOTICE-ja.md)
- [よくある質問](./docs/FAQ-ja.md)
- [llms.txt](./llms.txt)

---

編集：**Carlos Ulisses Flores** · [ulissesflores.com](https://ulissesflores.com) · [ORCID](https://orcid.org/0000-0002-6034-7765)
