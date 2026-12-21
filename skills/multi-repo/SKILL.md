---
name: multi-repo
description: 多仓库升级：生产者先验、正式包干净安装、逐库验收与回退。Use this whenever a shared package, library or SDK is upgraded or published and several consumer repositories must adopt it — ordering the rollout, replacing local links with the published version, and verifying each consumer. To plan a contract change itself, use complex first. It holds specific rules for this setup that differ from general practice, so read it before answering or acting. 共享包升级并推到多个仓库时用它。里面有发布后逐库干净安装和回退的要求。
---

# 多仓库升级

在获准的业务工作区保存共享需求与依赖顺序。公开工具仓库仅放合成示例。〔[SIM-009](../../memory/sim.md#sim-009)〕

- 一份变更记录上游契约、兼容窗口、回退方案和消费方列表。使用已有父级接力板，必要时显式指定 `start --board`。每个仓库单独核对 remote、工作树、分支和完整 SHA，旧授权不跨库复用。
- 先验证生产者，打本地包给第一个消费方走实际入口。记录包版本与摘要、锁文件和解析路径。未发布时只报告本地产物结果。
- 正式包可用后，干净安装，复核来源和版本，验证首个消费方后再推广。接口稳定、文件集合独立时才能并行。各仓库分别保留测试、构建、PR、CI、部署、复测及其证据，按本轮授权操作。
- 逐库运行 [verify](../../templates/VERIFICATION.md)，每份结果只绑定该库的目标提交。共享档案引用各库结果及上游包摘要。上游契约或产物改变时重跑受影响的消费者。回退先确认旧消费者与新服务的兼容性，按依赖逆序恢复并复验。

见[示例](../../examples/multi-repo-upgrade.md)。独立规格仓库可试用 [Stores](../../integrations/openspec.md)，没有它也能按相同顺序推进。
