<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-zh-CN-light.svg">
  <img src="assets/brand/banner-zh-CN-dark.svg" width="100%" alt="MiroFish Citation Edition：为被引用而生的非官方版本，原作者仍为 BaiFu (666ghj) 及上游贡献者">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-valid-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> 为被引用而制作的 MiroFish 非官方版本：软件相同，另加引用元数据、带 DOI 的存档版本和七种语言的文档。

**Languages:** [Hub](./README.md) | [English](./README-EN.md) | [Português do Brasil](./README-pt-BR.md) | [Italiano](./README-it.md) | [Español](./README-es.md) | [עברית](./README-he.md) | [日本語](./README-ja.md) | **简体中文**

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-zh-CN-light.svg">
  <img src="assets/brand/cards-zh-CN-dark.svg" width="100%" alt="从仓库读取的四项事实：7 种文档语言、沿用上游的 AGPL-3.0 许可证、本版所基于的上游版本 v0.1.2，以及引用时使用的 Zenodo 版本 DOI 10.5281/zenodo.19189253">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/cite-light.gif">
  <img src="assets/demo/cite-dark.gif" width="100%" alt="终端：uvx cffconvert --validate 报告引用元数据符合 1.2.0 版模式，uvx cffconvert -f apalike 输出带 Zenodo DOI 的 APA 引用">
</picture></p>
<p align="center"><sub>在仓库根目录录制的终端画面：验证引用元数据并输出 APA 引用。需要 <code>uv</code>；用 vhs 依据 <code>assets/demo/cite-*.tape</code> 录制；终端文字为英文。</sub></p>

## 这个仓库是什么

这是 **MiroFish** 的编辑与存档 fork。软件即上游提交 `1536a79` 的软件，代码没有改动：本版只改动了文档、元数据、图片和仓库工作流。

它的目的是让使用过 MiroFish 的研究能够引用一个固定的存档版本。

## MiroFish 是什么

MiroFish 的作者将其介绍为一个使用大量智能体和群体智能的预测引擎：它接收现实世界的材料，构建一个模拟世界，让智能体在其中互动，并撰写情景报告。本版没有检验这些预测。

## 如何引用

要准确引用这个存档版本，请使用版本 DOI `10.5281/zenodo.19189253`：

> BaiFu. (2026). *MiroFish Citation Edition* (Version 0.1.2-citation.1) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.19189253

涉及原作者、原始设计或原始实现时，请同时引用或提及上游仓库 <https://github.com/666ghj/MiroFish>。

GitHub 的“Cite this repository”按钮读取 [`CITATION.cff`](./CITATION.cff)。BibTeX 和其他情形见[引用指南](./docs/CITATION-GUIDE-zh-CN.md)。

## 作者

软件的作者仍是 **BaiFu (GitHub: 666ghj)** 和上游贡献者。**Carlos Ulisses Flores** 负责编辑、翻译和维护这个引用版，不是该软件的作者。DOI 标识的是这个 fork 的存档版本，不改变软件的作者。

## 本版新增的文件

- `CITATION.cff`、`codemeta.json`、`.zenodo.json`：引用和存档元数据
- `NOTICE*.md`：作者与来源
- `docs/CITATION-GUIDE*.md`、`docs/FAQ*.md`、`CHANGELOG*.md`：指南、问答和历史
- `llms.txt`：供语言模型使用的仓库简图
- `_README.md`、`_README-EN.md`：上游原来的 README
- `assets/`、`tests/`：图片、录屏和测试

`codemeta.json`、`assets/`、`tests/` 是在存档版本之后添加的，不包含在其中。

## 仓库状态

- 上游基础：`v0.1.2` 加提交 `1536a79`（只改了 README 中的一个链接）
- 本版：`0.1.2-citation.1`，标签 `v0.1.2-citation.1`
- 软件包清单保留上游版本 `0.1.0`
- 存档版本：<https://doi.org/10.5281/zenodo.19189253>
- 许可证：AGPL-3.0，沿用上游；文件头另有标注的为 CC-BY-4.0

## 链接

- [上游仓库](https://github.com/666ghj/MiroFish)
- [项目页面（英文）](https://ulissesflores.com/en/repositorios/mirofish-citation-edition)
- [引用指南](./docs/CITATION-GUIDE-zh-CN.md)
- [作者声明](./NOTICE-zh-CN.md)
- [常见问题](./docs/FAQ-zh-CN.md)
- [llms.txt](./llms.txt)

---

编辑：**Carlos Ulisses Flores** · [ulissesflores.com](https://ulissesflores.com) · [ORCID](https://orcid.org/0000-0002-6034-7765)
