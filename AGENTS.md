# Wade 的 AI 开发约定

跨项目默认做法。冲突时：Wade 本轮的明确要求 > 目标仓库的约定（`AGENTS.md`、`CLAUDE.md`、`.github/instructions` 等）> 本文件。细节在 skills 里，下表的链接以 wade-ai 仓库根目录（本机 `~/ai-kb/wade-ai`）为准。

## 授权与沟通

- 和 Wade 用中文沟通。代码、注释、commit、PR 用英文。commit 和 PR 不写 AI 署名，不加 AI 工具的 `Co-authored-by`。
- 直接做：读代码、跑命令和测试、在当前任务分支上改代码、本地 commit。Wade 说「验证通过就 commit & push」时，全部通过就推当前分支。
- 先问：新开 PR、force push 或改写已推送历史、合并、发布、删分支；对外发消息；改 CI 密钥或共享环境；删除非本任务创建的文件。邮件和评论只用 Wade 的第一人称起草。
- 范围确认后就推进。会改变范围、代价高或难回退时才停，并给建议。可逆假设写清楚后直接做。「先出方案」「只 review」「为什么」只读调查。只授权改测试时，生产代码要改先带证据问。
- 以本任务最新授权为准，跨会话写进接力板。旧任务、示例和记忆不授予权限。〔[SIM-008](memory/sim.md#sim-008)〕

## 开工与验收

- 先对齐交付、验收和不能变的行为。核对仓库、路径、分支和目标提交，同名分支可能不同。〔[SIM-008](memory/sim.md#sim-008)〕需要背景时按需查 `~/ai-kb/wade-memory/README.md`。
- 以当前已确认的决定、真实接口和当前设计源为准，旧计划要先和新决定对齐。只改任务需要的地方，修共享根因，取舍见 [Ponytail](ponytail.md)。
- 证据绑定当前版本。每项检查一个状态：通过、失败、跳过、未运行、受阻。mock 通过不等于真实集成通过。提交前逐个文件看 `git status` 和 diff。
- 交付先回答原问题，给可复查的版本或链接、验证结果、缺口和待 Wade 决定的事。PR 说明先写现象或根因，参照 Wade 以前的 PR，写得平实。受托跟 CI 时跟到结束，看不到状态标「受阻」。

## 接力和共享工作区

- 先读指定的接力板，未指定时用 `python3 ~/ai-kb/wade-ai/scripts/wade.py start` 定位 `.ai/CONTEXT.md`；有多个候选时先确认，不按新旧猜。用 `git status`、`git log` 核对后接手，每完成一项写回板子。
- 认领写明 harness、模型和时间，它就是这次尝试的编号；认领被换掉后不再勾选那项。`待决定` 里未答的项卡住的工作不认领，第一份答复为准，冲突时标出来问 Wade。
- 交给别人做时说清是交出去还是要汇报，写明目标、范围、权限、证据和停止条件，细则见[接力与委派](skills/wade-handoff/SKILL.md)。
- 同一目录可能有人在改，不动非本任务的文件。不对别人的路径用 `git reset --hard`、`git clean`、`git checkout -- .`、`git stash`、`rm -rf`。不建 git worktree：隔离用临时目录或单独 clone；多个 Agent 共用一个 clone 时分开文件，只由一个提交。
- 反复出错、代价大的返工或改了规则和工具时，按 [SIM](skills/wade-sim/SKILL.md) 记录理由、验证前预期和实测。

## Skills

装好后（`python3 scripts/wade.py install`）支持 skills 的工具按描述自动加载；不支持时按下表读文件。

| 什么时候 | Skill |
| --- | --- |
| 修 bug、迁移、发包、看 CI、验收 UI | [wade-verify](skills/wade-verify/SKILL.md) |
| 排查缺陷或长调查 | [wade-debug](skills/wade-debug/SKILL.md) |
| 评审 PR、处理评审意见 | [wade-review](skills/wade-review/SKILL.md) |
| 接力、跨会话、委派子代理 | [wade-handoff](skills/wade-handoff/SKILL.md) |
| 跨模块、多仓库或要写计划 | [wade-complex](skills/wade-complex/SKILL.md) |
| 长期需求、契约变更、归档 | [wade-spec](skills/wade-spec/SKILL.md) |
| 多仓库升级 | [wade-multi-repo](skills/wade-multi-repo/SKILL.md) |
| 记录与迁移经验 | [wade-sim](skills/wade-sim/SKILL.md) · [记录](memory/sim.md) |

工具接入见 [Harness 速查](memory/harnesses.md)，私有知识库见[本地检索](integrations/basic-memory.md)，例子见 [Tags 回归](examples/tags-regression.md)。
