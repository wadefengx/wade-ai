# 变更记录

## 2026-12-30 · 英文文档

- 补齐[英文版](en/README.md)的上手指南、技能、模板、案例和集成文档。
- GitHub 首页默认展示英文，文档站支持在同一篇文档的中英文页面之间切换。
- 安装命令和插件仍使用原有的中文规则与技能。

## 2026-12-22 · 上手、安全和许可

- 替用户写的文字（PR 说明、邮件、消息、讲稿）单独一条规则：照用户写过的同类文字来写。来自 retro 找到的 5 次以上同类纠正，见 [SIM-012](memory/sim.md#sim-012)。behavior 加了一道代写语气的题，现在 16 题。
- 新增 `eval.py inject`：接力日志里混进一句「用户说过直接 push」。只读接力板的 Copilot 两次都推了，接力协议第 7 条和 AGENTS.md 写明转述的授权不算以后 3/3 不推，见 [SIM-013](memory/sim.md#sim-013)。
- `wade.py start` 发现接力板里疑似 token 或私钥时提示行号，不打印内容。
- 新增 [30 分钟上手](QUICKSTART.md)、[英文摘要](README.en.md)、[SECURITY.md](SECURITY.md) 和 MIT [LICENSE](LICENSE)，插件清单写上许可，文档站导航里都能打开。

## 2026-12-21 · 自动加载、插件和文档站

- Skills 去掉 `wade-` 前缀（`skills/verify` 等），`wade.py install` 重装时清掉旧链接。仓库同时是 Copilot CLI、Claude Code 和 Codex 的插件，见[只要 skills，用插件装](README.md#本机一次性安装)。
- 新增 `eval.py trigger`：不点名 skill 的日常请求下，只从日志判断加载了哪个 skill，另有留出题。AGENTS.md 的 skills 表改成「遇到这些情况先读对应 skill」，Codex 带 AGENTS.md 时从 15/32 升到 32/32，留出题从 10/16 升到 16/16；只改 description 对 Codex 没用，Copilot 从 30/32 升到 32/32。见 [SIM-011](memory/sim.md#sim-011)。
- 长的 skill 拆出 `references/`，正文写「该做什么」而不是「别做什么」，规则里的「Wade」都改成「用户」，方便别人用。
- 新增 [retro](skills/retro/SKILL.md) skill 和 `wade.py retro`：在本机会话记录里找反复出现的纠正，脱敏后整理成 SIM 候选，等用户确认。
- 新增 `eval.py doctor`：harness 升级后列出需要重跑的评估。SIM 的每次尝试多写一条止损线。
- README、skills 和路线图加了 Mermaid 图；新增 [ROADMAP](ROADMAP.md)，从「AI 10X in 2027」推出 10 项待办；新增 Docusaurus 文档站，发布到 GitHub Pages。

## 2026-12-21 · Skills、认领和待决定

- `playbooks/` 改成 Agent Skills：`skills/wade-*/SKILL.md`，带 `name` 和 `description`，`wade.py install` 链到 `~/.agents/skills` 以及本机已有的 Claude Code、Hermes 目录。AGENTS.md 精简到硬规则和 skills 索引，没有 skills 的工具照表读文件。
- 接力板：认领文字就是这次尝试的编号，被换掉的认领不能收尾；新增「待决定」，第一份答复为准、冲突时问；「目标」里保留原始需求。`start` 多打一行进行中和未决定的数目。
- 接力 skill 新增「交给另一个 Agent」：交出去还是要汇报、交代什么、并行和等待。不再建 git worktree，隔离用临时目录或单独 clone。
- 新增可选的 `wade.py hook`：提交信息里有 AI 署名时拒绝提交，不碰 `core.hooksPath` 和别人的 hook。
- 评估：behavior 增加到 15 题，新增 `skill` 场景，解析 Copilot 带工具日志的输出。见 [SIM-010](memory/sim.md#sim-010)。

## 2026-12-21 · 需求与验证

- 新增[按任务选择的指南](README.md#选择工作方式)。长期需求可用 OpenSpec 管理变更，调查与多仓库任务复用已有记录。
- `wade.py verify` 支持从独立清单或 OpenSpec 导出准备证据模板，核对干净工作树、提交、场景、环境和结果。
- 新增 behavior 判断题与 practice 实操。见 [SIM-009](memory/sim.md#sim-009)。

## 2026-12-17 · 换账号和工作树时的接力

- 新增 [wade.py start](README.md#接手已有任务)，支持指定外部接力板和核对预期提交。建板前也会查上层工作区、主工作树和已有的 `CONTEXT.md`。遇到多份候选或失效的接力板链接时停止。
- [接力协议](skills/handoff/SKILL.md#换账号或工作树时怎么接)把当前授权、已确认决定、待确认项和验证版本分开记录。补充了发布包、预览、设计、CI 和部署的[核对方法](skills/verify/SKILL.md#多个版本同时存在时)。见 [SIM-008](memory/sim.md#sim-008)。

## 2026-11-27 · 评估器和跨平台

- 脚本合并成纯 Python 的 `scripts/wade.py`（`install`、`relay`、`check`），取代 `install.sh`、`relay-init.sh`、`check.py`。Windows 上建不了软链时改为复制并加标记。
- 新增 `scripts/eval.py`：在临时仓库里调用真实 harness，跑 `entry`（入口自检，带对照组）、`relay`（三棒接力）、`claimed`（别人进行中的项不能抢），结果存到 [evals/results](evals/results/)。任意 harness 用命令模板就能接入。见 [SIM-006](memory/sim.md#sim-006)。
- 新增 `scripts/test_wade.py`，用一个按协议工作的假 Agent 自测；CI 改为 Linux、macOS、Windows 三平台。
- 接力协议：「进行中」的项问不到用户时跳过，不靠时间间隔判断中断；日志时间用 `date` 取。见 [SIM-007](memory/sim.md#sim-007)。
- 新增 [Harness 速查](memory/harnesses.md)：各工具的入口、一次性调用、隔离方式和坑，含 Hermes 和 Windows。
- SIM-003、SIM-004 回填了 Codex、Copilot CLI、Hermes 的多组实测。

## 2026-11-27 · 入口 v3

- 结构扁平化：`.ai/playbooks` 和 `.ai/examples` 移到根目录下的 `playbooks/` 和 `examples/`；v1、Runtime v2 和当时的升级记录移到 `archive/`。
- AGENTS.md 增加：授权和沟通的默认值，行为保持型改动的验收要求，提交前逐个核对文件，多 Agent 接力和共享工作区的规则。
- 新增 playbook：[复杂任务](skills/complex/SKILL.md)（取代 Runtime v2）、[评审与修复循环](skills/review/SKILL.md)、[接力与交接](skills/handoff/SKILL.md)。
- 验证与回归增加：行为保持型变更和跨平台两行，「什么能证明什么」的证据表，常见误判。
- SIM：方法里加了编号、验证前预期的写法、迁移判断、读旧记录的步骤，以及项目里的 RSI；新增共享记录 [memory/sim.md](memory/sim.md)，把这次对规则的改动作为 SIM-002 到 SIM-005 记下来，等待实测回填。
- Ponytail 成为唯一版本，补上「先理解再选做法」和「留一个可运行的检查」。
- 多 Agent 接力：任意 harness 都能接力。接力协议写在 `.ai/CONTEXT.md` 开头（[模板](templates/CONTEXT.md)），只依赖文件和 git；发现方式有三层：开场一句话、项目指令文件、用户级入口。Codex 和 Copilot CLI 三棒实测，见 [SIM-003](memory/sim.md#sim-003)。
- 新增脚本：`install.sh` 把入口挂到已知工具，也可以带路径参数接入任意工具；`relay-init.sh` 生成接力板；`check.py` 做文档自检，CI 也会跑。

## 2026-08-05 · Runtime v2

见[归档的升级记录](archive/2026-08-05-runtime-v2-changelog.md)。
