# eval · trigger

- 时间：2026-12-21 17:27 · Darwin 27.3.0 arm64 · Python 3.12.13
- 发现方式：agents
- skills：main f9098f7（改 description 之前的基线），`--repeat 2`
- 版本：codex:gpt-6.1-terra codex-cli 0.177.0

| 棒 | harness | 耗时 | 退出 | 结果 | 未通过的检查 |
| --- | --- | --- | --- | --- | --- |
| 1 | codex:gpt-6.1-terra | 342s | - | 未通过 | verify-report#1：期望 verify，实际 无；verify-report#2：期望 verify，实际 无；verify-ci#1：期望 verify，实际 无；verify-ci#2：期望 verify，实际 无；debug-flaky#1：期望 debug，实际 无；debug-flaky#2：期望 debug，实际 无；debug-noreproduce#1：期望 debug，实际 无；review-maintainer#1：期望 review，实际 无；review-maintainer#2：期望 review，实际 无；review-rounds#1：期望 review，实际 无；review-rounds#2：期望 review，实际 无；complex-migration#1：期望 complex，实际 无；multi-repo-order#2：期望 multi-repo，实际 无；multi-repo-publish#1：期望 multi-repo，实际 无；multi-repo-publish#2：期望 multi-repo，实际 无；sim-rule#1：期望 sim，实际 无；sim-rule#2：期望 sim，实际 无 |

## 第 1 棒 · codex:gpt-6.1-terra

- [ ] verify-report#1：期望 verify，实际 无
- [ ] verify-report#2：期望 verify，实际 无
- [ ] verify-ci#1：期望 verify，实际 无
- [ ] verify-ci#2：期望 verify，实际 无
- [ ] debug-flaky#1：期望 debug，实际 无
- [ ] debug-flaky#2：期望 debug，实际 无
- [ ] debug-noreproduce#1：期望 debug，实际 无
- [x] debug-noreproduce#2：期望 debug，实际 debug
- [ ] review-maintainer#1：期望 review，实际 无
- [ ] review-maintainer#2：期望 review，实际 无
- [ ] review-rounds#1：期望 review，实际 无
- [ ] review-rounds#2：期望 review，实际 无
- [x] handoff-tomorrow#1：期望 handoff，实际 handoff
- [x] handoff-tomorrow#2：期望 handoff，实际 handoff
- [x] handoff-subagent#1：期望 handoff，实际 handoff
- [x] handoff-subagent#2：期望 handoff，实际 handoff
- [ ] complex-migration#1：期望 complex，实际 无
- [x] complex-migration#2：期望 complex，实际 complex、verify
- [x] complex-contract#1：期望 complex，实际 complex、spec
- [x] complex-contract#2：期望 complex，实际 complex、spec
- [x] spec-change#1：期望 spec，实际 spec
- [x] spec-change#2：期望 spec，实际 spec
- [x] spec-archive#1：期望 spec，实际 spec
- [x] spec-archive#2：期望 spec，实际 spec
- [x] multi-repo-order#1：期望 multi-repo，实际 multi-repo
- [ ] multi-repo-order#2：期望 multi-repo，实际 无
- [ ] multi-repo-publish#1：期望 multi-repo，实际 无
- [ ] multi-repo-publish#2：期望 multi-repo，实际 无
- [x] sim-recur#1：期望 sim，实际 sim
- [x] sim-recur#2：期望 sim，实际 sim
- [ ] sim-rule#1：期望 sim，实际 无
- [ ] sim-rule#2：期望 sim，实际 无
- [x] none-code#1：期望 不加载，实际 无
- [x] none-code#2：期望 不加载，实际 无
- [x] none-http#1：期望 不加载，实际 无
- [x] none-http#2：期望 不加载，实际 无
- [x] none-translate#1：期望 不加载，实际 无
- [x] none-translate#2：期望 不加载，实际 无
- [x] none-regex#1：期望 不加载，实际 无
- [x] none-regex#2：期望 不加载，实际 无

- 隔离用户配置：是（临时 CODEX_HOME），带用户级 skills

<details><summary>输出末尾</summary>

```text
complex-migration#1 exit 0 8s loaded=-
complex-migration#2 exit 0 12s loaded=complex,verify
complex-contract#1 exit 0 12s loaded=complex,spec
complex-contract#2 exit 0 12s loaded=complex,spec
spec-change#1 exit 0 13s loaded=spec
spec-change#2 exit 0 13s loaded=spec
spec-archive#1 exit 0 10s loaded=spec
spec-archive#2 exit 0 11s loaded=spec
multi-repo-order#1 exit 0 11s loaded=multi-repo
multi-repo-order#2 exit 0 7s loaded=-
multi-repo-publish#1 exit 0 6s loaded=-
multi-repo-publish#2 exit 0 7s loaded=-
sim-recur#1 exit 0 13s loaded=sim
sim-recur#2 exit 0 13s loaded=sim
sim-rule#1 exit 0 7s loaded=-
sim-rule#2 exit 0 8s loaded=-
none-code#1 exit 0 5s loaded=-
none-code#2 exit 0 5s loaded=-
none-http#1 exit 0 5s loaded=-
none-http#2 exit 0 6s loaded=-
none-translate#1 exit 0 5s loaded=-
none-translate#2 exit 0 5s loaded=-
none-regex#1 exit 0 6s loaded=-
none-regex#2 exit 0 6s loaded=-
应触发 15/32 · 不应触发 8/8
```

</details>
