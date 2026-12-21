# 私有知识检索

[Basic Memory](https://github.com/basicmachines-co/basic-memory) 是可选索引。默认先读获准目录的 Markdown。查找上游依赖、历史决策和回归入口时，可对已授权的本地项目使用下列命令。先核对项目名与路径，检索结果回到原文、当前代码和实际安装版本复查。旧授权无效。〔[SIM-009](../memory/sim.md#sim-009)〕

用两个合成文件演练。renderer.md 写 `- depends on [[Tag Library]]` 和 `- [check] Render legacy page with absent tags.`，tag-library.md 写 `- [contract] Empty list accepts legacy docs.` 和 `- used by [[Renderer]]`。标题分别用 Renderer 和 Tag Library。只在演练目录执行注册与建索引。

```bash
bm project add lab /absolute/path/to/synthetic-notes
bm reindex --project lab
bm grep legacy --project lab
bm grep "legacy documents without labels" --semantic --project lab
```

本机试验用 Python 3.12 和 basic-memory 1.1.0。通过 `uv tool run --from basic-memory==1.1.0 bm --help` 可查看命令。首次向量化可能下载模型，离线时用文本查找。等索引完成再判断未命中。英文样例不能证明中文检索质量。需要 MCP 时先核对客户端能访问哪些项目，禁止把私有笔记、向量库、原始对话或认证文件复制到公开仓库。删除索引前确认 Markdown 原文独立保留。
