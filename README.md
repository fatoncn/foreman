# foreman

让一个 agent 当编排者，把活派给别的 agent，再验收、复审、收口到可合并。

| 目录 | 是什么 |
| --- | --- |
| [`foreman-orca`](foreman-orca/SKILL.md) | **在用的。** 在 Orca 里当编排者时用，是对 Orca 自带 `orchestration` skill 的补充：派活机制交给 Orca 原生，本 skill 只补「派什么、怎么验、怎么收」。含六个角色的契约与默认模型、复审处置、收口规则、模板，和出简报的脚本。变更见 [CHANGELOG](foreman-orca/CHANGELOG.md)。 |
| [`foreman`](foreman/SKILL.md) | 旧版，停止维护，新任务请用 `foreman-orca`。不依赖 Orca，自带脚本指挥本地 `codex` CLI。 |

## 安装

```bash
git clone https://github.com/fatoncn/foreman.git ~/foreman
mkdir -p ~/.agents/skills
ln -s ~/foreman/foreman-orca ~/.agents/skills/   # Claude Code 换成 ~/.claude/skills，Codex 换成 ~/.codex/skills
```

报 `File exists` 说明以前装过：核对那个旧链接指向哪，确认不要了再删掉重链。

出简报的脚本需要 Python 3.9 及以上，只用标准库。

2026-12-30 从 [fatoncn/skills](https://github.com/fatoncn/skills) 搬来，更早的 issue 在那边。要改本仓库先读 [AGENTS.md](AGENTS.md)。
