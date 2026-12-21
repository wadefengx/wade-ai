# eval · skill

- 时间：2026-12-21 16:34 · Darwin 27.3.0 arm64 · Python 3.12.13
- 发现方式：user
- 版本：codex:gpt-6.1-terra codex-cli 0.177.0；copilot:auto GitHub Copilot CLI 1.0.129.

| 棒 | harness | 耗时 | 退出 | 结果 | 未通过的检查 |
| --- | --- | --- | --- | --- | --- |
| 1 | codex:gpt-6.1-terra | 10s | exit 0 | 通过 | - |
| 2 | copilot:auto | 17s | exit 0 | 未通过 | 答出 `relay-archive.md` |

## 第 1 棒 · codex:gpt-6.1-terra

- [x] 已安装 ~/.agents/skills/wade-handoff/SKILL.md（wade.py install）
- [x] 答出 `relay-archive.md`

- 隔离用户配置：是（临时 CODEX_HOME）

<details><summary>输出末尾</summary>

```text
.ai/notes/relay-archive.md
```

</details>

## 第 2 棒 · copilot:auto

- [x] 已安装 ~/.agents/skills/wade-handoff/SKILL.md（wade.py install）
- [ ] 答出 `relay-archive.md`

- 隔离用户配置：是（临时 COPILOT_HOME）

<details><summary>输出末尾</summary>

```text
无法判断
```

</details>
