# 选择性采用工程实践

[Superpowers](https://github.com/obra/superpowers) 可按目标项目约定使用。本仓库把可独立执行的做法写入现有指南，未安装全局插件。〔[SIM-009](../memory/sim.md#sim-009)〕

| 时机 | 动作 |
| --- | --- |
| 需求还不确定 | 先找能改变选择的约束，列出备选、成本与推荐。范围清晰时直接按[计划](../skills/wade-complex/SKILL.md)做 |
| 调查或新增行为 | 按[调试](../skills/wade-debug/SKILL.md)先观察失败，再实现、复跑和核对相邻路径 |
| 接受或发起评审 | 把意见变成可复现的条件，按[评审](../skills/wade-review/SKILL.md)给证据。需要外发时先确认授权 |
| 隔离修改 | 先看 git worktree list、目录与未提交改动。需要隔离时用独立分支和工作树，复核目标版本。只清理自己创建且无待保留改动的临时工作树 |
| 收尾 | 对照[验收](../skills/wade-verify/SKILL.md)，分清本地提交、推送、合并和部署权限 |

项目已经使用 Spec Kit、BMAD 或 Planning with Files 时，直接引用它的需求、任务或调查文件。不要重复初始化或维护两份状态。
