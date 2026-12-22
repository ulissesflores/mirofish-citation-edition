<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-zh-CN-light.svg">
  <img src="assets/brand/banner-zh-CN-dark.svg" width="100%" alt="MiroFish Citation Edition：为被引用而生的非官方版本，原始作者身份仍属于 BaiFu (666ghj) 及上游贡献者">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-ready-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> 面向学术引用的 MiroFish 非官方多语言 fork，重点服务于软件引用、Zenodo 归档，以及搜索与 LLM 的高可发现性。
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

这个仓库是 **MiroFish** 的一个编辑型、归档型 fork。它的目标是让软件更容易被正确引用、更容易被发现，也更容易被多语言用户理解。它保留上游项目的许可证与来源关系，同时补充引用元数据、Zenodo 归档元数据、多语言文档、来源声明、FAQ，以及 `llms.txt` 清单。

## MiroFish 是什么

MiroFish 在上游项目中被描述为一种多智能体预测引擎和群体智能系统。它从现实世界接收种子材料，构建高保真的平行数字世界，并让大量智能体在其中交互、演化并生成情景报告。

## 为什么要做这个引用版

- 通过 `CITATION.cff` 启用 GitHub 原生的软件引用能力。
- 通过 `.zenodo.json` 为 Zenodo DOI 归档做准备。
- 通过多语言精编文档降低语言门槛。
- 通过明确标题、实体名称和 FAQ 风格内容，提升搜索引擎、answer engine 和 LLM 的可发现性。
- 清楚声明作者归属、来源关系与编辑范围，避免让 fork 看起来像原始作者。
- 把一个稳定、可引用的版本锚定到上游 **v0.1.2** release 线以及本 fork 的当前状态。

## 作者归属与署名政策

软件原始作者身份仍然属于 **BaiFu (GitHub: 666ghj)** 以及上游贡献者。**Ulisses Flores** 在这里被标注为本引用版的策展人/编辑/翻译者/维护者，而不是核心软件的原始作者。为这个 fork 铸造的任何 DOI，只标识这个派生版本的归档 release，不会改写原始作者身份。

## 这个 fork 的范围

- 多语言编辑型文档。
- 面向 GitHub 与 Zenodo 的机器可读引用元数据。
- 清晰的来源与署名声明。
- 面向搜索的 FAQ 与面向 LLM 的仓库地图。
- 为了稳定引用而设计的 release 与 changelog 规范。
- 未来可能有打包或编辑层面的改进，但都会明确记录。

## 推荐引用流程

- `CITATION.cff` 生效后，使用 GitHub 的 “Cite this repository” 功能。
- 引用这个归档版本时，请使用版本 DOI `10.5281/zenodo.19189253`。
- 如果你需要准确指向研究中实际使用的多语言引用版，请引用这个 fork 的归档 release。
- 如果你讨论的是原始作者身份、原始实现或上游创新，也应提及或补充引用 MiroFish 的上游仓库。

## 本版本新增的文件

- `CITATION.cff` — GitHub 引用元数据。
- `.zenodo.json` — Zenodo 专用归档元数据。
- `NOTICE*.md` — 作者归属、来源关系与引用伦理。
- `CHANGELOG*.md` — 透明的编辑发布历史。
- `docs/CITATION-GUIDE*.md` — 面向人的引用说明。
- `docs/FAQ*.md` — 适合搜索与问答引擎的 FAQ 文档。
- `llms.txt` — 面向 LLM 的仓库导航清单。

## 面向 SEO / GEO / LLM 的可发现性设计

文档有意使用明确的实体名称、搜索式问题、简明摘要、稳定版本标签和机器可读元数据。这样可以提升传统搜索、问答引擎和语言模型的检索与 grounding 效果，同时避免对作者身份或官方关系产生错误暗示。

## 建议设置的 GitHub Topics

`mirofish, multi-agent-systems, swarm-intelligence, research-software, software-citation, zenodo, multilingual-documentation, llms-txt, agpl, scientific-citation`

## 仓库状态

- 上游项目：`https://github.com/666ghj/MiroFish`
- 上游 release 锚点：`v0.1.2`
- 在 `v0.1.2` 之后额外包含的上游 commit：`1536a79`
- 引用版版本：`0.1.2-citation.1`
- release 标签：`v0.1.2-citation.1`
- 仍保留上游内部包 manifest 版本：`0.1.0`
- 版本 DOI：`10.5281/zenodo.19189253`
- Zenodo 记录：`https://zenodo.org/records/19189253`
- 从上游保留的许可证：AGPL-3.0

## 快速链接

- [上游仓库](https://github.com/666ghj/MiroFish)
- [引用指南](./docs/CITATION-GUIDE-zh-CN.md)
- [来源声明](./NOTICE-zh-CN.md)
- [FAQ](./docs/FAQ-zh-CN.md)
- [llms.txt](./llms.txt)

---

由 **Ulisses Flores** 策展 · https://www.ulissesflores.com
