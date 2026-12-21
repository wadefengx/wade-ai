# 验收记录

从独立来源取得完整目标提交号，如 PR 的 head。进入对应的干净工作树。多份接力板时传入 `--board PATH`。未提交的修改先按[验证指南](../skills/wade-verify/SKILL.md)记录工作区证据，提交后再复跑。验收文件可放在仓库外或接力板已有的本地目录 `.ai/notes/`。〔[SIM-009](../memory/sim.md#sim-009)〕

## 手工清单

按已确认的需求写 plan.json。检查编号唯一，每个环境单独一项。

```json
{
  "TAG-01": {"scenario": "Empty change list succeeds", "environment": "local-cli"},
  "TAG-02": {"scenario": "Old HTML opens after build", "environment": "site"}
}
```

```bash
WADE="$HOME/ai-kb/wade-ai/scripts/wade.py"
python3 "$WADE" verify plan.json observed.json --expect "$TARGET_SHA" --prepare
# Fill in observed.json after checking the actual outputs.
python3 "$WADE" verify plan.json observed.json --expect "$TARGET_SHA"
```

## 从 OpenSpec 导入

用 `openspec show check-tags --json` 导出当前变更，或用 `openspec show tag-validation --json` 导出现行规格。导出含本地路径，保存在私有目录。每次核对都重新导出，确保规格来源、版本及条数正确。使用已存在的外部目录 `$RUN`。

```bash
openspec show check-tags --json > "$RUN/change.json" &&
python3 "$WADE" verify "$RUN/change.json" "$RUN/observed.json" --expect "$TARGET_SHA" --openspec local --prepare
# Collect results, refresh the export and check the same environment.
openspec show check-tags --json > "$RUN/change.json" &&
python3 "$WADE" verify "$RUN/change.json" "$RUN/observed.json" --expect "$TARGET_SHA" --openspec local
```

每个场景生成一项，保留需求正文和场景原文。一次一个目标环境，其他环境另存一份。支持 OpenSpec 2.4.1 的现行规格和 ADDED、MODIFIED 变更。删除、重命名或混合环境请写手工清单，并覆盖已删除行为。变更只含增量，既有契约另验。

## 如何填写

`--prepare` 只新建待填文件，不覆盖。保留原键与 scenario，填入实测环境、实测完整 SHA、证据和状态。例如下列记录中的 SHA 仅作格式示意。

```json
{
  "TAG-01": {
    "scenario": "Empty change list succeeds",
    "environment": "local-cli",
    "sha": "0123456789abcdef0123456789abcdef01234567",
    "evidence": "python3 -m unittest test_tags.EmptyList, 1 test passed, zero paths returned",
    "status": "passed"
  }
}
```

状态取 passed、failed、skipped、not-run、blocked。缺项、多项、重复键、空证据、版本或场景变化、环境不符及非通过状态均返回 1。上例缺 TAG-02，预期失败。参数错误返回 2。记录一致返回 0。只检查 Git 可见状态和记录一致性，不运行证据中的命令，也无法发现虚构结果、遗漏在清单外的需求或被忽略的产物。仍需核对原始记录。
