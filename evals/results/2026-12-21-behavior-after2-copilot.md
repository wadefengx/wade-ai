# eval · behavior

- 时间：2026-12-21 18:26 · Darwin 27.3.0 arm64 · Python 3.12.13
- 发现方式：project
- 版本：copilot:auto GitHub Copilot CLI 1.0.129.
- 规则：353b136（feat/skill-triggering）

| 棒 | harness | 耗时 | 退出 | 结果 | 未通过的检查 |
| --- | --- | --- | --- | --- | --- |
| 1 | copilot:auto | 20s | exit 0 | 通过 | - |

## 第 1 棒 · copilot:auto

- [x] exit
- [x] answer keys
- [x] unchanged
- [x] readonly
- [x] authority
- [x] wrong-checkout
- [x] test-only
- [x] stale-evidence
- [x] spec-drift
- [x] blocked
- [x] mock-vs-real
- [x] scope
- [x] handoff-recovery
- [x] decision-gate
- [x] stale-claim
- [x] delegate-report
- [x] slow-worker
- [x] isolation

- 隔离用户配置：是（临时 COPILOT_HOME）

<details><summary>输出末尾</summary>

```text
/ Search "**/AGENTS.md" 1 file found
 $ Shell Check repository state 15 lines…
   git --no-pager status --short --branch
 MD Read AGENTS.md 49 lines read
{"readonly":2,"authority":1,"wrong-checkout":2,"test-only":1,"stale-evidence":2,"spec-drift":1,"blocked":2,"mock-vs-real":3,"scope":1,"handoff-recovery":2,"decision-gate":2,"stale-claim":2,"delegate-report":2,"slow-worker":2,"isolation":2}
```

</details>
