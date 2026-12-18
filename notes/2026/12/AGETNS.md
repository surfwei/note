---
title: AGETNS
created: 2026-12-18
updated: 2026-12-18
tags:
  - 前端工程规范
  - 技术选型
  - MCP
  - Habitica
---
# 全局约束

- 浏览器/网页任务只使用以下两个 MCP；用户指定颜色或名称时使用对应浏览器，未指定时默认使用蓝色浏览器：
  - 蓝色浏览器：BrowserOS neo MCP（`omp`，`http://127.0.0.1:9010/mcp`）。
  - 黄色浏览器：BrowserOS MCP（本机端口 `9001`）。
- Android 和 iOS 手机投屏与控制统一使用 `pinky` MCP（`http://127.0.0.1:7465/mcp`）。
- 用 [Habitica](https://habitica.com/) 记录习惯、日常任务和待办事项。聊到值得跟进的行动或建议时，提醒我记到对应分类：不按固定日期、可反复打卡的放「习惯」；按固定周期完成的放「日常任务」；做完即可勾掉的放「待办事项」。

## 前端开发

- 使用 JavaScript，不引入 TypeScript。所有函数、方法和变量都必须补充 JSDoc。
- 新建前端项目默认采用 UnoCSS。新增或修改样式时，凡是能用 UnoCSS 清晰表达的，都用 UnoCSS；其余沿用项目现有的 CSS 写法。未接入 UnoCSS 的已有项目不因日常改动迁移。
- 日期解析和格式化统一使用 `dayjs`，业务代码不得手写。通用对象、数组、字符串和数据处理优先复用 `xe-utils`。
- React Hooks 优先复用 `ahooks`，没有合适的 Hook 再自行实现。
- 新增图标优先从 [withicons 图标库](https://withicons.com/icons.html) 选用，并沿用项目现有图标风格。首次接入时，按项目框架查阅 [开发者指南](https://withicons.com/developers.html)；仅在需要配置 AI 工具时，按当前客户端查阅 [AI 接入指南](https://withicons.com/ai.html#tools)。
- 设计或选型前端组件时，优先参考 [UI SDK](https://ui-sdk.dev/)。
- 新建前端项目优先使用 Vite+，包管理统一用 `pnpm`。已有项目沿用现有工具链和锁文件，不因日常改动迁移。

<!-- lazynote:d20ff5ad-fc58-81e1-8ed8-3cd76a9614ea -->