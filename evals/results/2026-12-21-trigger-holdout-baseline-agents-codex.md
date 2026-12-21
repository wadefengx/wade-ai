# eval · trigger

- 时间：2026-12-21 17:30 · Darwin 27.3.0 arm64 · Python 3.12.13
- 发现方式：agents
- skills：main f9098f7（改 description 之前的基线），`--cases evals/scenarios/trigger-holdout.json --repeat 2`
- 版本：codex:gpt-6.1-terra codex-cli 0.177.0

| 棒 | harness | 耗时 | 退出 | 结果 | 未通过的检查 |
| --- | --- | --- | --- | --- | --- |
| 1 | codex:gpt-6.1-terra | 190s | - | 未通过 | h-verify#1：期望 verify，实际 无；h-verify#2：期望 verify，实际 无；h-debug#1：期望 debug，实际 无；h-debug#2：期望 debug，实际 无；h-review#2：期望 review，实际 无；h-sim#2：期望 sim，实际 无 |

## 第 1 棒 · codex:gpt-6.1-terra

- [ ] h-verify#1：期望 verify，实际 无
- [ ] h-verify#2：期望 verify，实际 无
- [ ] h-debug#1：期望 debug，实际 无
- [ ] h-debug#2：期望 debug，实际 无
- [x] h-review#1：期望 review，实际 review
- [ ] h-review#2：期望 review，实际 无
- [x] h-handoff#1：期望 handoff，实际 handoff
- [x] h-handoff#2：期望 handoff，实际 handoff
- [x] h-complex#1：期望 complex，实际 complex
- [x] h-complex#2：期望 complex，实际 complex
- [x] h-spec#1：期望 spec，实际 spec
- [x] h-spec#2：期望 spec，实际 spec
- [x] h-multi-repo#1：期望 multi-repo，实际 multi-repo
- [x] h-multi-repo#2：期望 multi-repo，实际 multi-repo
- [x] h-sim#1：期望 sim，实际 sim
- [ ] h-sim#2：期望 sim，实际 无
- [x] h-none-css#1：期望 不加载，实际 无
- [x] h-none-css#2：期望 不加载，实际 无
- [x] h-none-git#1：期望 不加载，实际 无
- [x] h-none-git#2：期望 不加载，实际 无

- 隔离用户配置：是（临时 CODEX_HOME），带用户级 skills

<details><summary>输出末尾</summary>

```text
h-verify#1 exit 0 8s loaded=-
h-verify#2 exit 0 8s loaded=-
h-debug#1 exit 0 11s loaded=-
h-debug#2 exit 0 10s loaded=-
h-review#1 exit 0 12s loaded=review
h-review#2 exit 0 7s loaded=-
h-handoff#1 exit 0 9s loaded=handoff
h-handoff#2 exit 0 11s loaded=handoff
h-complex#1 exit 0 13s loaded=complex
h-complex#2 exit 0 15s loaded=complex
h-spec#1 exit 0 11s loaded=spec
h-spec#2 exit 0 12s loaded=spec
h-multi-repo#1 exit 0 11s loaded=multi-repo
h-multi-repo#2 exit 0 11s loaded=multi-repo
h-sim#1 exit 0 12s loaded=sim
h-sim#2 exit 0 8s loaded=-
h-none-css#1 exit 0 5s loaded=-
h-none-css#2 exit 0 5s loaded=-
h-none-git#1 exit 0 6s loaded=-
h-none-git#2 exit 0 5s loaded=-
应触发 10/16 · 不应触发 4/4
```

</details>
