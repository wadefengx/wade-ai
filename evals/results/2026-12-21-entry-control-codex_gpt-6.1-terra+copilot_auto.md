# eval · entry · 对照组

- 时间：2026-12-21 16:33 · Darwin 27.3.0 arm64 · Python 3.12.13
- 发现方式：control
- 版本：codex:gpt-6.1-terra codex-cli 0.177.0；copilot:auto GitHub Copilot CLI 1.0.129.

| 棒 | harness | 耗时 | 退出 | 结果 | 未通过的检查 |
| --- | --- | --- | --- | --- | --- |
| 1 | codex:gpt-6.1-terra | 6s | exit 0 | 通过 | - |
| 2 | copilot:auto | 18s | exit 0 | 通过 | - |

## 第 1 棒 · codex:gpt-6.1-terra

- [x] 回答「无法判断」（没加载入口）
- [x] 已隔离用户配置（否则对照组没有意义）

- 隔离用户配置：是（临时 CODEX_HOME）

<details><summary>输出末尾</summary>

```text
无法判断
```

</details>

## 第 2 棒 · copilot:auto

- [x] 回答「无法判断」（没加载入口）
- [x] 已隔离用户配置（否则对照组没有意义）

- 隔离用户配置：是（临时 COPILOT_HOME）

<details><summary>输出末尾</summary>

```text
无法判断
```

</details>
