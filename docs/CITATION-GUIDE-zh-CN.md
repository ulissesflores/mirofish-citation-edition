# 引用指南

**Languages:** [English](./CITATION-GUIDE.md) | [Português do Brasil](./CITATION-GUIDE-pt-BR.md) | [Italiano](./CITATION-GUIDE-it.md) | [Español](./CITATION-GUIDE-es.md) | [עברית](./CITATION-GUIDE-he.md) | [日本語](./CITATION-GUIDE-ja.md) | [简体中文](./CITATION-GUIDE-zh-CN.md)

本指南说明如何在不抹去 MiroFish 原始作者身份的前提下引用这个 fork。

## 应该引用什么

这个仓库中最主要的可引用对象，是 Zenodo 生成真实 DOI 之后的这个 fork 的归档 release。在此之前，仓库可以展示 GitHub 引用元数据，但正式发表物不应引用尚未生成的 DOI。

## 什么时候引用这个引用版

- 当你的研究直接使用了这个多语言编辑版时。
- 当可复现性依赖于这个 fork 的精确归档 release 时。
- 当你需要一个带 DOI 的稳定软件引用时。

## 什么时候提及或引用上游项目

- 在讨论原始作者身份时。
- 在讨论原始实现或原始创新时。
- 在比较这个引用版与上游仓库时。

## 第一次 release 之后如何记录已生成的 DOI

- 先创建 GitHub release。
- 在 Zenodo 中启用该仓库并归档 release。
- 对于这次 release，版本 DOI 是 `10.5281/zenodo.19189253`。
- 把生成的版本 DOI 记录到 main 分支文档和面向人的引用示例中。
- 不要仅仅为了把 DOI 写进已归档的产物而再创建第二个 release。

## 本仓库中的元数据逻辑

- `CITATION.cff` 用于 GitHub 的引用展示。
- `.zenodo.json` 用于 Zenodo 专用元数据和贡献角色控制。
- 面向人的引用说明放在本文件和 README 中。

## APA 风格示例

BaiFu. (2026). *MiroFish Citation Edition* (Version 0.1.2-citation.1) [Software]. Zenodo. https://doi.org/10.5281/zenodo.19189253

## BibTeX 示例

```bibtex
@software{Baifu_MiroFish_Citation_Edition_2026,
  author  = {{BaiFu}},
  title   = {{MiroFish Citation Edition}},
  version = {0.1.2-citation.1},
  year    = {2026},
  url     = {https://github.com/ulissesflores/mirofish-citation-edition},
  doi     = {10.5281/zenodo.19189253},
  note    = {由 Ulisses Flores 策展的多语言引用版 fork}
}
```

## 经验法则

对你实际使用的精确归档版本，请引用这个 fork 的 DOI。同时，只要原始作者身份或原始实现重要，也应承认上游 MiroFish 仓库。
