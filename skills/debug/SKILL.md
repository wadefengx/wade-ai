---
name: debug
description: 调试流程：固定复现、找对照路径、可推翻的假设、修前失败修后通过。Use this whenever investigating a bug or unexpected behavior — flaky or intermittent failures, bugs you can't reproduce locally or that only users hit, tracing an error to its root cause, or a review comment that claims a bug. It holds specific rules for this setup that differ from general practice, so read it before answering or acting. 排查缺陷、偶发失败、复现不了时都用它。里面有固定复现、可推翻假设和修前失败修后通过的要求。
---

# 调试与回归

适用于可复现的缺陷、偶发故障和评审提出的问题。已有失败用例能抓住缺陷时直接复用。只读任务仅调查，不改代码或创建记录。〔[SIM-009](../../memory/sim.md#sim-009)〕

1. 固定版本、入口、输入、环境和期望结果。保存最短的失败命令和关键诊断。偶发问题记录尝试次数与失败次数，不把一次成功当成修复。
2. 找一条正常路径作对照。从用户入口追到第一个输出与契约不同的边界。沿途记录实际值、默认值和错误传播，检查所有消费方是否共用该边界。
3. 写一个能被推翻的假设，预测只改变一个变量后的结果，再实验。例如怀疑调用方把缺失清单转成空数组，就对比缺失与显式空清单进入校验器的值。两者仍有区别时转查校验器。
4. 先让回归用例因原始问题失败，排除夹具、权限或缺依赖引起的失败。最小修改后复跑同一命令，再跑正常对照、相邻入口和[仓库门禁](../verify/SKILL.md)。重构只放在修复所需范围内。
5. 无法复现时保留证据和下一步实验。两种修法都失败时回到调用链，核对前提。长调查把排除项写到项目已有调查记录或 [findings](../../templates/FINDINGS.md)，接力板只留链接和下一步。

收到评审意见先复述可观察的失败条件，核对版本、契约和反例。成立就补回归，不成立给出证据，不确定标明缺什么。按[评审循环](../review/SKILL.md)控制范围。
