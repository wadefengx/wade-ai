---
name: retro
description: 会话复盘：从本机 Agent 会话记录里找出用户反复纠正的地方，脱敏后整理成 SIM 候选，用户确认后再写。Use this whenever the user asks for a retro or review of recent agent sessions, asks what keeps going wrong or what they keep correcting, says the same complaint has come up again across sessions, or wants to find rules worth adding from past conversations. It holds specific rules for this setup that differ from general practice, so read it before answering or acting. 复盘最近的会话、找反复出现的纠正时用它。里面有只在本机读、脱敏和等用户确认的步骤。
---

# 会话复盘

发现「这是第二次了」原来靠用户记性。复盘把这一步交给 Agent：读本机的会话记录，找出用户反复纠正的地方，整理成 [SIM](../sim/SKILL.md) 候选，由用户决定写不写。

会话记录里有项目代码、内部链接和个人信息。整个过程只在本机做，原文不进 commit、PR、issue 或任何对外的消息。

## 步骤

1. **取原始材料。** 运行 `python3 wade.py retro --days 14`（`wade.py` 在 wade-ai 仓库的 `scripts/` 下：克隆安装在 `~/ai-kb/wade-ai/scripts/`，插件安装在插件目录里）。它读 Copilot CLI、Codex 和 Claude Code 的本机会话记录，按关键词挑出像是纠正的用户消息，每条一行：日期、工具、项目目录名、前 300 字。邮箱、常见 token 格式和长随机串会被替换，家目录换成 `~`。关键词会漏，用户说「还有别的」时加 `--all` 看全部消息。没有脚本时，直接读这些目录里最近两周的 `.jsonl`：`~/.copilot/session-state/*/events.jsonl`、`~/.codex/sessions/`、`~/.claude/projects/`。
2. **筛。** 去掉不是纠正的（比如「不要再扩大范围」是任务要求，不是对 Agent 的纠正）。剩下的按根因归组，同一个根因在不同项目、不同工具里出现也算一组。只出现一次的放进「观察」，不当候选。
3. **对照已有规则。** 每组先查 AGENTS.md、相关 skill、`memory/sim.md` 和项目的 `.ai/memory/sim.md`。已经有规则还反复出现，说明规则没写到位或没被加载，候选写成「改哪条、为什么没生效」；没有规则的，写成新增。
4. **列给用户。** 每个候选写：

   ```markdown
   ### C1 <一句话问题>
   - 出现：N 次，<日期范围>，<工具>，<项目目录名>
   - 例子：<一两句，已脱敏，去掉人名、链接和内部代号>
   - 现有规则：<文件和位置，或「没有」>
   - 提议：<改哪里、改成什么>
   - 预期：<改了以后下次怎样算有效>
   ```

5. **等确认。** 用户认可的候选，按 [SIM](../sim/SKILL.md) 写条目和预期，再改规则。没认可的不写。用户要求保密的项目，候选只写进那个项目的 `.ai/memory/sim.md`，不进公共仓库。

## 规则

- 只读会话记录，不改、不删、不上传。
- 给用户看的例子要脱敏，宁可少引一句。脚本的替换只是兜底，引用前自己再看一遍。
- 复盘的产出是候选清单。写规则、开 PR 之类的后续动作按正常授权走。
- 候选按出现次数和代价排，最多列 5 条。
