# 引用ガイド

**Languages:** [English](./CITATION-GUIDE.md) | [Português do Brasil](./CITATION-GUIDE-pt-BR.md) | [Italiano](./CITATION-GUIDE-it.md) | [Español](./CITATION-GUIDE-es.md) | [עברית](./CITATION-GUIDE-he.md) | [日本語](./CITATION-GUIDE-ja.md) | [简体中文](./CITATION-GUIDE-zh-CN.md)

このガイドでは、MiroFish の元の著者性を消さずにこの fork を引用する方法を説明します。

## 何を引用すべきか

このリポジトリで主要な引用対象となるのは、Zenodo が実 DOI を発行した後の、この fork のアーカイブ済み release です。それ以前でも GitHub には引用メタデータを表示できますが、未発行 DOI を最終出版物で使ってはいけません。

## この引用版を引用するべき場面

- 研究でこの多言語編集版を直接利用した場合。
- 再現性がこの fork の正確なアーカイブ release に依存する場合。
- DOI 付きの安定したソフトウェア引用が必要な場合。

## upstream プロジェクトに言及・引用すべき場面

- 元の著者性を論じる場合。
- 元の実装または元の革新を論じる場合。
- この引用版と upstream リポジトリを比較する場合。

## 初回 release 後に発行済み DOI を記録する方法

- GitHub release を作成する。
- Zenodo でリポジトリを有効化し、その release をアーカイブする。
- 発行された version DOI を main ブランチのドキュメントと人向けの引用例に記録する。
- すでにアーカイブ済みの成果物へ DOI を埋め込むためだけに、2 回目の release を作成しない。

## このリポジトリにおけるメタデータの考え方

- `CITATION.cff` は GitHub の引用表示向けです。
- `.zenodo.json` は Zenodo 固有メタデータと contributor 役割制御向けです。
- 人間向けの引用説明はこの文書と README に置かれています。

## APA スタイル用テンプレート（release 後に発行 DOI を挿入）

BaiFu. (2026). *MiroFish Citation Edition* (Version 0.1.2-citation.1) [Software]. Zenodo. https://doi.org/[Zenodo が初回 release 後に発行した version DOI を挿入]

## BibTeX 例

```bibtex
@software{Baifu_MiroFish_Citation_Edition_2026,
  author  = {{BaiFu}},
  title   = {{MiroFish Citation Edition}},
  version = {0.1.2-citation.1},
  year    = {2026},
  url     = {https://github.com/ulissesflores/mirofish-citation-edition},
  doi     = {[Zenodo が初回 release 後に発行した version DOI を挿入]},
  note    = {Ulisses Flores によりキュレーションされた多言語引用対応 fork}
}
```

## 実務上の目安

実際に使用したアーカイブ版に対して fork の DOI を引用してください。さらに、元の著者性や元実装が重要な場合は upstream の MiroFish リポジトリも認識してください。
