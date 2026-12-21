---
name: sim
description: SIM（Self-Improvement Memory）：把教训变成有预期、有实测的改进。Use this whenever the same problem or root cause happens a second time, after costly rework or a missed check, when someone wants to capture a lesson so it doesn't recur, or when changing agent rules, skills, tools, CI or harness and needs evidence it got better. It holds specific rules for this setup that differ from general practice, so read it before answering or acting. 同一个坑又踩了、想沉淀经验、改 Agent 规则时都用它。里面有编号、验证前预期和实测的记录格式。
---

# SIM · Self-Improvement Memory

SIM 按反复出现的问题分组，记录每次改动的理由、改动前的预测、实测结果和评估的上下文，下一轮再决定保留、调整、替换还是撤回。只记问题和根因时效果时好时坏，要连同尝试过的改动、预期和实测一起记，失败的也记。在 wade-ai 里，Agent 读的规则（AGENTS.md 和 skills）就是 harness，项目里的规则、测试、CI 门禁和脚本也是。出处、论文结论和它在接力里的对应见 [references/background.md](references/background.md)。

## 什么时候写

- 同一个根因第二次出现。
- 一次代价大的返工或漏验，比如被用户指出，或者推送后才发现。
- 改了规则、工具、CI、测试框架或 harness，wade-ai 自己的规则也算。
- 同样的做法在另一个项目、模型或环境里结果不同。

一次性的笔误、只和本次任务相关的细节，写进交付说明就够了，不写 SIM。

## 写在哪里

- 项目的记录用项目已有的工程笔记。没有的话，默认放在 `.ai/memory/sim.md`，进不进 git 按项目约定。
- 脱敏后能跨项目用的，整理进 [wade-ai 的 SIM 记录](../../memory/sim.md)。不写真实人名、内部链接、客户和账号信息。

## 用旧记录之前

1. 按症状或根因查索引，例如「构建成功但没有验证到目标产物」。
2. 先看旧记录的适用范围和评估上下文（项目、入口、工具版本、模型）和现在差多少。
3. 旧诊断能解释眼前的失败时，从旧诊断开始。
4. 已经试过且撤回的方向，有新证据时才再试。
5. 上下文差别很大时，具体用例的结论只当线索。按条目里「换项目复验」写的步骤先验证一遍，再决定用不用。

## 写一次尝试

1. **改之前**，在条目下新建一个尝试小节，写明理由和验证前的预期：预期会修好什么，哪些旧行为保持不变，什么结果说明这次尝试失败。再写一条止损线，比如「再试一次还达不到预期就回退，记为放弃」，到线就停，不一直调下去。状态先写「待验证」。预期必须在跑验证之前写进文件，否则就失去了对照的意义。
2. **验证之后**，回填实测：修好了什么，没修好什么，出现了什么新问题，还有什么没验证。附上证据。
3. **决定**：保留、调整、替换、撤回，或继续待验证。已经合进去、后来又撤回的尝试也留着，下次就不会再走同一条路。
4. **迁移判断**，从这四类里选一个：
   - 直接复用：原样适用于别的项目。
   - 改写后复用：机制适用，具体参数或命令要按项目调整。
   - 继承并扩展：在别的项目里作为起点，再往上加。
   - 依赖具体环境：只在当时的平台、版本或配置下成立。
5. **回链**：被改动的规则行末加 `〔SIM-xxx〕`，让读规则的人知道它为什么存在。
6. 补记以前的事时，小节标题写「回顾性整理」，验证前预期写「当时无记录」。

## 模板

新条目照 [references/template.md](references/template.md) 写。发现两条记录其实是同一个根因时，合并成一条，旧 ID 写进「别名」，索引里保留旧 ID 并指向新条目。
