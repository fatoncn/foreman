# 改这个仓库时读

给来改 skill 的 agent。用 skill 干活的不用读这份，读 `foreman-orca/SKILL.md`。

- `foreman-orca/`：在用的，改动都落在这里。
- `foreman/`：旧版，停止维护。不修、不同步，用户点名才改。它的自测 `foreman/scripts/selftest.sh` 要在登录过 `codex` 的机器上跑，CI 不跑。

## 怎么改

1. **先对齐再动手。** 改规则前把要改的文字给用户看过；动到「什么时候把事情交给用户」的，一定先问。
2. **加规则前先查 Orca 原生有没有**（`orca skills get orchestration`）。原生已经管的不写；规则之间冲突，改冲突的那条，不加例外绕过去。
3. **具体模型名只写在 `foreman-orca/references/orchestrate.md` 第 1 节的角色表里**，别处只说性质。
4. **改了规则，同时改脚本。** `foreman-orca/scripts/brief.py` 按规则出简报，每条检查旁边注明了对应的规则；`test_brief.py` 存着规则原句，原句变了测试会失败。测试失败时先核对脚本的行为，两边一致后再更新测试里的原句，不要只改原句让它变绿。**新加的规则测试发现不了**，要不要让脚本也查，自己判断。
5. **每次改动升 `foreman-orca/SKILL.md` 的版本号，并在 `foreman-orca/CHANGELOG.md` 顶上写一条**：改了什么、为什么。只动本文件、README 或 CI 的不用升。
6. **改 skill 走极简流程**：派复审，最多两轮，只修重的；第 2 轮默认同时派减法复审。规则见 `foreman-orca/references/orchestrate.md` 第 7 节。

## 推送

- 不开 PR，直接推 `main`。推之前先跑 `python3 check.py`，不过不推；推完看 CI，红了马上修。
- `git add` 只加点名的文件，工作区里可能有别的会话留下的东西。
- 不强推、不改写 `main` 的历史。

## 红线

- **公开仓库**：不写内部仓库名、内部 PR 和 issue、业务内容、人名、机器路径、凭证。例子和测试数据用编的。
- 用户机器上的 skill 是直接链到本仓库检出目录的，改到一半就会被正在跑的 agent 读到。改动大的，在单独的 worktree 里改完再合过来。
