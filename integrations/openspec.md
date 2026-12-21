# OpenSpec 接入

已有 [OpenSpec](https://github.com/Fission-AI/OpenSpec) 项目先看配置和活动变更。新项目只在确定要维护长期规格时接入，先用临时目录演练。单次修复沿用[调试指南](../skills/wade-debug/SKILL.md)。〔[SIM-009](../memory/sim.md#sim-009)〕

```mermaid
flowchart LR
  N["openspec new change"] --> I["按 status 依次写<br/>proposal、design、specs、tasks"]
  I --> V["openspec validate --strict"]
  V --> A["wade.py verify<br/>回到真实入口核实"]
  A -- 证据不全 --> I
  A -- 满足归档条件 --> R["openspec archive"]
  R --> S["validate --specs --strict<br/>检查 Git 差异和保留场景"]
```

## 单库

试验版本为 Node 22.24.0、OpenSpec 2.4.1。可在工具目录运行 `npm install --prefix "$TOOLS" node@22.24.0 @fission-ai/openspec@2.4.1`，当前终端将 `$TOOLS/node_modules/.bin` 放到 PATH 开头。先核对 node 和 openspec 版本。不要在业务包中引入开发流程依赖。

```bash
openspec init --tools none --no-animation
openspec new change check-tags
openspec status --change check-tags
openspec instructions proposal --change check-tags
```

只在首次初始化时用 init。按 status 给出的依赖依次查询 instructions 的 proposal、design、specs、tasks。变更目录内保留动机与影响面、设计取舍、按能力划分的增量要求及可执行清单。修改既有要求时复制完整段落，保留旧场景。见[实测案例](../examples/openspec-workflow.md)。

```bash
openspec validate check-tags --strict
openspec status --change check-tags
```

用[验收工具](../templates/VERIFICATION.md)从 JSON 导入场景，回到真实入口核实证据。制品齐全仅代表文档到位。满足[归档条件](../skills/wade-spec/SKILL.md)后在本地运行 `openspec archive check-tags`，再用 `openspec validate --specs --strict` 核对现行规格，检查 Git 差异和保留场景。

## 两个仓库共享一份规格

[Stores](https://github.com/Fission-AI/OpenSpec#stores) 仍属试验能力。先在隔离用户目录建立本地示例，目录使用绝对路径。

```bash
openspec store setup docs-demo --path "$STORE" --no-init-git
openspec store doctor docs-demo
openspec new change share-tags --store docs-demo
```

只在两个空的试验仓库各建一个 `openspec/config.yaml`，内容为 `store: docs-demo`。分别运行 `openspec list`，应看到同一 share-tags。在 Store 填好现行规格后，两边分别运行 `openspec validate --specs --strict` 和 `openspec show tag-validation --json`，比较来源与场景。

不要先运行 init 创建本地规格根再绑定共享根。已有本地规格时先核对归属和冲突，保留原文件。初次试验无需推送。团队采用时单独核对共享仓库访问权限、版本和每个消费方的[验收](../skills/wade-multi-repo/SKILL.md)。
