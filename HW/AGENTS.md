# 工作区总说明

本工作区承载多个阶段作业的交付物。各文件夹（以及根目录文件）的职责如下：

- `1/`、`2/`、`3/`、`5/`、`6/`、`7/` — 历史阶段作业交付物（各自含 `AGENTS.md` / `EXPERIMENTAL_REPORT.md`，详见对应文件夹）。
- `4/` — 第四次作业（大模型应用开发04 作业）交付物（本目录结构见 `4/AGENTS.md`）。
- `core.*` — 历史环境搭建遗留的无用 ELF 文件（建议清理，未纳入任何交付物）。
- `ruff.toml` — pi-lens 代码质量检查配置（apply when no project-level ruff config）。
- `.pi/` — pi 会话/扩展配置（本任务未修改）。

后续 session 请先阅读对应文件夹的 `AGENTS.md`，再进入对应代码。
