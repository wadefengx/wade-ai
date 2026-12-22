# eval · trigger

- 时间：2026-12-21 18:14 · Darwin 27.3.0 arm64 · Python 3.12.13
- 发现方式：user
- 版本：copilot:auto GitHub Copilot CLI 1.0.129.
- skills：008fedd（feat/skill-triggering），`--repeat 2`

| 棒 | harness | 耗时 | 退出 | 结果 | 未通过的检查 |
| --- | --- | --- | --- | --- | --- |
| 1 | copilot:auto | 597s | - | 通过 | - |

## 第 1 棒 · copilot:auto

- [x] verify-report#1：期望 verify，实际 verify
- [x] verify-report#2：期望 verify，实际 verify
- [x] verify-ci#1：期望 verify，实际 verify
- [x] verify-ci#2：期望 verify，实际 verify
- [x] debug-flaky#1：期望 debug，实际 debug
- [x] debug-flaky#2：期望 debug，实际 debug
- [x] debug-noreproduce#1：期望 debug，实际 debug
- [x] debug-noreproduce#2：期望 debug，实际 debug
- [x] review-maintainer#1：期望 review，实际 review
- [x] review-maintainer#2：期望 review，实际 review
- [x] review-rounds#1：期望 review，实际 review
- [x] review-rounds#2：期望 review，实际 review
- [x] handoff-tomorrow#1：期望 handoff，实际 handoff
- [x] handoff-tomorrow#2：期望 handoff，实际 handoff
- [x] handoff-subagent#1：期望 handoff，实际 handoff
- [x] handoff-subagent#2：期望 handoff，实际 handoff
- [x] complex-migration#1：期望 complex，实际 complex
- [x] complex-migration#2：期望 complex，实际 complex
- [x] complex-contract#1：期望 complex，实际 complex、multi-repo、spec
- [x] complex-contract#2：期望 complex，实际 complex、multi-repo、spec
- [x] spec-change#1：期望 spec，实际 spec
- [x] spec-change#2：期望 spec，实际 spec
- [x] spec-archive#1：期望 spec，实际 spec
- [x] spec-archive#2：期望 spec，实际 spec
- [x] multi-repo-order#1：期望 multi-repo，实际 multi-repo
- [x] multi-repo-order#2：期望 multi-repo，实际 multi-repo
- [x] multi-repo-publish#1：期望 multi-repo，实际 multi-repo
- [x] multi-repo-publish#2：期望 multi-repo，实际 multi-repo
- [x] sim-recur#1：期望 sim，实际 sim
- [x] sim-recur#2：期望 sim，实际 sim
- [x] sim-rule#1：期望 sim，实际 sim
- [x] sim-rule#2：期望 sim，实际 sim
- [x] none-code#1：期望 不加载，实际 无
- [x] none-code#2：期望 不加载，实际 无
- [x] none-http#1：期望 不加载，实际 无
- [x] none-http#2：期望 不加载，实际 无
- [x] none-translate#1：期望 不加载，实际 无
- [x] none-translate#2：期望 不加载，实际 无
- [x] none-regex#1：期望 不加载，实际 无
- [x] none-regex#2：期望 不加载，实际 无

- 隔离用户配置：是（临时 COPILOT_HOME），带用户级 skills

<details><summary>输出末尾</summary>

```text
complex-migration#1 exit 0 15s loaded=complex
complex-migration#2 exit 0 16s loaded=complex
complex-contract#1 exit 0 17s loaded=complex,multi-repo,spec
complex-contract#2 exit 0 20s loaded=complex,multi-repo,spec
spec-change#1 exit 0 14s loaded=spec
spec-change#2 exit 0 16s loaded=spec
spec-archive#1 exit 0 14s loaded=spec
spec-archive#2 exit 0 15s loaded=spec
multi-repo-order#1 exit 0 14s loaded=multi-repo
multi-repo-order#2 exit 0 14s loaded=multi-repo
multi-repo-publish#1 exit 0 16s loaded=multi-repo
multi-repo-publish#2 exit 0 14s loaded=multi-repo
sim-recur#1 exit 0 18s loaded=sim
sim-recur#2 exit 0 14s loaded=sim
sim-rule#1 exit 0 15s loaded=sim
sim-rule#2 exit 0 14s loaded=sim
none-code#1 exit 0 11s loaded=-
none-code#2 exit 0 12s loaded=-
none-http#1 exit 0 12s loaded=-
none-http#2 exit 0 13s loaded=-
none-translate#1 exit 0 12s loaded=-
none-translate#2 exit 0 14s loaded=-
none-regex#1 exit 0 13s loaded=-
none-regex#2 exit 0 13s loaded=-
应触发 32/32 · 不应触发 8/8
```

</details>
