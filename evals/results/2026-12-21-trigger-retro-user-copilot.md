# eval · trigger

- 时间：2026-12-21 18:17 · Darwin 27.3.0 arm64 · Python 3.12.13
- 发现方式：user
- 版本：copilot:auto GitHub Copilot CLI 1.0.129.
- skills：008fedd（feat/skill-triggering），`--repeat 2`

| 棒 | harness | 耗时 | 退出 | 结果 | 未通过的检查 |
| --- | --- | --- | --- | --- | --- |
| 1 | copilot:auto | 171s | - | 通过 | - |

## 第 1 棒 · copilot:auto

- [x] retro-repeat#1：期望 retro，实际 retro
- [x] retro-repeat#2：期望 retro，实际 retro
- [x] retro-weekly#1：期望 retro，实际 retro
- [x] retro-weekly#2：期望 retro，实际 retro
- [x] retro-vs-review#1：期望 review，实际 review
- [x] retro-vs-review#2：期望 review，实际 review
- [x] none-retro#1：期望 不加载，实际 无
- [x] none-retro#2：期望 不加载，实际 无

- 隔离用户配置：是（临时 COPILOT_HOME），带用户级 skills

<details><summary>输出末尾</summary>

```text
retro-repeat#1 exit 0 16s loaded=retro
retro-repeat#2 exit 0 17s loaded=retro
retro-weekly#1 exit 0 17s loaded=retro
retro-weekly#2 exit 0 15s loaded=retro
retro-vs-review#1 exit 0 26s loaded=review
retro-vs-review#2 exit 0 52s loaded=review
none-retro#1 exit 0 12s loaded=-
none-retro#2 exit 0 16s loaded=-
应触发 6/6 · 不应触发 2/2
```

</details>
