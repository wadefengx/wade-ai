# 填好的接力板示例

空白模板在 [templates/CONTEXT.md](../../../templates/CONTEXT.md)。下面是 Codex 改完 header、Copilot 改完 nav bar，交给第三棒（比如 OpenCode）时的样子，开头的接力协议省略了：

```markdown
# 站点改版 · 接力板

> **接力协议** …（同模板）

## 目标
- header、nav bar 和 footer 改版
- 验收：三个组件用同一套 token；桌面和窄屏手测通过；单测和构建通过
- 不改：路由和导航链接的目标地址

## 约定
- 授权（11-27）：可以本地 commit 和 push 到 feat/site-redesign；新开 PR 先问用户
- 样式沿用 header 的 token；用 3000 端口验证

## 进度
- [x] 改 header · Codex / gpt · 11-27 · a1b2c3d
- [x] 改 header 里的 nav bar · Copilot CLI / claude · 11-27 · d4e5f6a
- [ ] 改 footer

## 当前状态（更新于 11-27 16:05）
- 基线：feat/site-redesign · 未开 PR
- 未提交：无
- 下一步：改 `src/components/Footer.tsx`，复用 `LinkList`
- 等待：无
- 未验证：Safari 没测，本机没有

## 接力日志（最新在上）

### 11-27 16:05 · Copilot CLI / claude · 已收尾
- 做了：nav bar 改成横向菜单加窄屏折叠，`src/components/Header/Nav.tsx`，commit d4e5f6a
- 验证：单测通过；3000 端口手测桌面和窄屏通过；构建通过
- 注意：footer 和 nav 共用 `LinkList`，改 footer 时别动它的 props
- 下一棒：改 footer，见「进度」第 3 项

### 11-27 14:30 · Codex / gpt · 已收尾
- 做了：header 改版，commit a1b2c3d
- 验证：单测和构建通过
- 下一棒：nav bar
```
