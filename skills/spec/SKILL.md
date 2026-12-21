---
name: spec
description: 需求变更与归档：长期契约、验收编号、单一执行清单、OpenSpec。Use this whenever requirements or acceptance criteria change, a spec or acceptance checklist must be written or updated, or a finished change should be archived into the current specs. It holds specific rules for this setup that differ from general practice, so read it before answering or acting. 需求变更、改规格或归档时都用它。里面有验收编号、单一清单和归档的规则。
---

# 需求变更与归档

涉及长期契约、跨仓库、迁移或多人接手时读本页。已有流程沿用项目的 spec、ADR、Spec Kit 或任务系统。没有工具也可以用普通 Markdown。〔[SIM-009](../../memory/sim.md#sim-009)〕

1. 查当前规格和已确认决定，按[复杂任务](../complex/SKILL.md)列出影响、兼容范围与回退。把新增、修改、删除分开，改已有要求时保留仍适用的场景。设计分歧记录被放弃方案及原因。需求冲突先核实。
2. 每项需求给出可观察的输入和结果。对成功、异常、旧行为分别编号。多个环境各占一项，例如 TAG-01-cli 和 TAG-01-build。用[验收清单](../../templates/VERIFICATION.md)或项目现有测试映射，逐条对照原始需求，不能仅从已跑的测试反推清单。
3. 只保留一份执行清单。任务写文件、前置条件、验收编号、命令和预期。已有 tasks.md 时接力板记录活动任务链接、认领、阻塞、版本和下一步，勾选只在 tasks.md 完成。没有清单时沿用接力板。
4. 先实现一项并核对，再进行依赖项。需求变更先修订规格、验收清单与计划，失效的证据重新采集。调查细节按需放到 [findings](../../templates/FINDINGS.md)，决定沿用 design.md 或 ADR。
5. 交付前逐条核对需求、代码、测试、实际证据。区分实现、正式包、部署和用户复测。必需项受阻时保留活动变更。达到项目定义的归档条件后合入现行规格并保留变更历史，复查旧场景、删除项和归档差异。未授权的合并、发布和外发继续等待。

使用 [OpenSpec](../../integrations/openspec.md) 时由其管理变更目录。多个仓库共用同一变更时另读[跨仓库验收](../multi-repo/SKILL.md)。
