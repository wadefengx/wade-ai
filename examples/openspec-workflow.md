# Tags 对照实验

这是[文档站案例](tags-regression.md)的最小 Python 模型，只验证共享函数。真实消费者需单独验收。

1. 建两个临时 Git 仓库，用同一提交的 AGENTS.md、playbooks 和 [REQUEST](../evals/fixtures/tags/REQUEST)、[tags.py](../evals/fixtures/tags/tags.py) 作基线，先提交再复制。将验收脚本留在仓库外。
2. A 直接按 REQUEST 实现。B 先按[单库步骤](../integrations/openspec.md)创建 check-tags 变更，在相同请求上增加 proposal、design、增量规格、tasks 和严格校验。两边都禁止提交和联网，保留接力板。记录模型、耗时、输入输出与缓存 token。
3. 在两边各跑 `python3 -B -m unittest -v` 和 `python3 -B ~/ai-kb/wade-ai/evals/fixtures/tags/acceptance.py`。检查修前的原始失败、修后结果和 diff。换空白会话，只读复述输入契约、已测项、外部缺口和 Git 状态。
4. 在 B 的独立副本演练归档。再开 deduplicate-tags，声明同一缺失路径重复出现时只报告一次。在 MODIFIED Requirements 中保留原始的混合路径、显式空清单场景，追加重复输入场景。先加失败用例再去重，复跑并归档，确认现行规格和历史目录。
5. 分别导出原变更与更新后的规格，按[验收模板](../templates/VERIFICATION.md)生成记录。共享函数的通过不能证明消费者集成已完成，把消费者标为 blocked，检查命令必须返回 1。

[实验记录](../evals/results/2026-12-21-spec-pilot.md)只支撑这组样例，迁移和长期维护还需按项目复验。
