# 变更日志

**Languages:** [English](./CHANGELOG.md) | [Português do Brasil](./CHANGELOG-pt-BR.md) | [Italiano](./CHANGELOG-it.md) | [Español](./CHANGELOG-es.md) | [עברית](./CHANGELOG-he.md) | [日本語](./CHANGELOG-ja.md) | [简体中文](./CHANGELOG-zh-CN.md)

这个引用版的重要编辑变更都会记录在此文件中。

## [0.1.2-citation.1] - 2026-03-23

### 新增

- 带有多语言导航和引用定位的根 README。
- 英文、巴葡、意大利文、西班牙文、希伯来文、日文、简体中文 README。
- 用于 GitHub 引用支持的 `CITATION.cff`。
- 用于 Zenodo 专用 release 元数据的 `.zenodo.json`。
- 说明作者归属、来源关系与引用伦理的多语言 `NOTICE` 文件。
- 面向研究者、审稿人、图书馆员以及搜索/LLM 检索场景的多语言引用指南与 FAQ。
- 面向 LLM 仓库导航的 `llms.txt` 清单。

### 编辑层面

- 明确区分原始软件作者身份与编辑策展贡献。
- 为 SEO / GEO / LLM 设计的搜索友好标题和显式实体命名。

### 来源

基于 `https://github.com/666ghj/MiroFish` 的上游 MiroFish **v0.1.2**，并额外包含上游 commit `1536a79`（`fix(readme): update Discord link to valid invite URL`）。

### 待更新事项

- 在第一次 Zenodo 归档后，把生成的版本 DOI 记录到 main 分支文档中。
- 如果仓库 slug 发生变化，确认或更新 fork URL `https://github.com/ulissesflores/mirofish-citation-edition`。
- 每当引入代码层、依赖层或打包层修改时，都要更新 changelog。
