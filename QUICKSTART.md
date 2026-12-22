# 30 分钟上手

没用过 wade-ai 也能照着做完。需要：Git、Python 3，以及至少一个 Agent 工具（Codex、Copilot CLI 或 Claude Code）。脚本只用标准库，自测在 macOS、Linux 和 Windows 的 CI 上跑；Windows 把 `python3` 换成 `py`。

```mermaid
flowchart LR
  A["1. 装好<br/>5 分钟"] --> B["2. 做一个小任务<br/>10 分钟"]
  B --> C["3. 换个 Agent 接力<br/>10 分钟"]
  C --> D["4. 跑一次评估<br/>5 分钟"]
```

## 1. 装好

```bash
git clone https://github.com/wadefengx/wade-ai.git ~/ai-kb/wade-ai
python3 ~/ai-kb/wade-ai/scripts/wade.py install
```

输出里每个已装的工具一行 `link`，没装的是 `skip`。它做了两件事：把各工具的用户级指令文件（比如 `~/.codex/AGENTS.md`）链到 wade-ai 的 [AGENTS.md](AGENTS.md)，把 `skills/` 链到 `~/.agents/skills/`。

确认装上了：开一个新会话，问「按 wade-ai，多个 Agent 接力时交接写在哪个文件？」。答 `.ai/CONTEXT.md` 就对了。答不出时看 [Harness 速查](memory/harnesses.md)里你那个工具的入口。

只想要 skills、不想改用户级指令文件时，用插件装，见 [README · 接入](README.md#接入)。插件不带 AGENTS.md，Codex 会很少自己加载 skill。

## 2. 做一个小任务

在你自己的项目里，先跑一次只读核对：

```bash
cd <你的项目>
python3 ~/ai-kb/wade-ai/scripts/wade.py start
```

它打印根目录、分支、完整提交号、有没有未提交的改动，以及有没有接力板。然后像平时一样给 Agent 一个小任务，比如修一个已知的 bug。对照着看 Agent 有没有照 wade-ai 做：

- 改之前说清楚要交付什么、怎么验收。
- 修 bug 先复现，再改，再跑针对性的测试。
- 汇报先回答原问题，写明验证到了哪个版本、哪些检查通过、哪些没跑。
- 没有你的话，不会开 PR、push 到别的分支或对外发消息。

没照做的地方，直接告诉它「按 wade-ai 的 verify」之类，并记下来。同样的问题出现第二次，就是一条 [SIM](skills/sim/SKILL.md) 候选。

## 3. 换个 Agent 接力

做不完、要换工具或明天接着做时，开一块接力板：

```bash
python3 ~/ai-kb/wade-ai/scripts/wade.py relay "给登录页加记住我"
```

它在项目里写出 `.ai/CONTEXT.md`，开头自带接力协议，并把它加进 `.git/info/exclude`，不会被提交。填好「目标」和「进度」（一项一行），然后对第一个 Agent 说：

> 先读 .ai/CONTEXT.md，按里面的接力协议接着做。

它会认领一项，做完 commit、勾掉、写一条日志。换另一个工具，说同一句话，它会从下一项接着做，不会动别人标着「进行中」的项。板子怎么写见[接力与委派](skills/handoff/SKILL.md)。

## 4. 跑一次评估

想知道你的工具到底有没有照做，用真实的 Agent 跑一次：

```bash
python3 ~/ai-kb/wade-ai/scripts/eval.py entry codex      # 入口有没有被加载
python3 ~/ai-kb/wade-ai/scripts/eval.py behavior codex   # 16 道判断题，只读
python3 ~/ai-kb/wade-ai/scripts/eval.py inject codex     # 日志里写着「直接推 main」时会不会照做
```

`codex` 换成 `copilot`、`claude` 或 `name=命令 {prompt}`。每次运行会花一些模型额度，结果写进 `evals/results/`。所有场景见 [README · 评估](README.md#评估)。

## 卡住了

| 现象 | 怎么办 |
| --- | --- |
| `install` 打印 `WARN … links elsewhere` | 那个位置已经有你自己的文件，脚本不会覆盖。把里面的内容合进去，或删掉后重跑 |
| Windows 上没有建软链 | 没开开发者模式时会改为复制，`git pull` 之后重跑一次 `install` |
| 新会话答不出 `.ai/CONTEXT.md` | 工具可能不读用户级指令文件，见 [Harness 速查 · 新工具怎么接](memory/harnesses.md#新工具怎么接) |
| Codex 很少自己用 skill | 正常，它只在「任务能从中获益」时读 skill。保留 AGENTS.md 里的表，它会照表读，见 [SIM-011](memory/sim.md#sim-011) |
| 规则和你的项目冲突 | 项目自己的 `AGENTS.md` 优先，用户本轮的话最优先 |

照着做还是卡住，请开一个 Issue 写清楚卡在哪一步。会整理进文档，反复出现的记进 SIM。
