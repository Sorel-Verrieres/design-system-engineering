<!-- last_verified: 2026-12-29 | upstream_anchor: IBM Carbon v11 + Carbon for AI + Carbon MCP -->
# Platform Dialect: IBM Carbon v11

适用范围：企业级高数据密度系统与多框架产品（React / Angular / Vue / Svelte / Web Components）。

## Design Philosophy

- 强调企业级工程秩序、跨框架一致性、可解释性与增强人类智能。
- 面向 AI 工作流时，通过 Carbon for AI 与 Carbon MCP 同时守住视觉边界与 API 真实性。

## 2x Grid & Density Modes

- **最大断点**：1584px（99rem）。
- **三种布局模型**：开工前先选定 Editorial（居中）、Product & docs（左对齐）或 High-density（全宽，超断点按 2 栏递增）。
- **三档 Gutter**：Wide（32px）、Narrow（16px）与 Condensed（1px），支持嵌套 subgrid；内容骨架常依托四栏对齐。

## Themes, Layering & Packages

- **v11 Token 命名**：采用 `[element]-[role]-[order]-[state]`，非分层 Token 不再以数字结尾；排版统一使用 `$body-01` / `$body-compact-02` 等语义预设。
- **四套主题与内联混搭**：支持 `white` / `g10` / `g90` / `g100`，可通过 `Theme` 组件在局部实现内联主题（例如浅色主页面搭配 `g100` Shell 或侧栏）。
- **四级 Layering**：`base` / `layer-01` / `layer-02` / `layer-03`，支持显式 Token 与 Contextual `Layer` 组件双轨管理。
- **包与样式**：React 项目使用 `@carbon/react` 与 `@carbon/styles`（Dart Sass / Sass Modules），严禁混入已废弃的 v10 包名。

## Carbon for AI & MCP Discipline

- **AI 专属视觉资产**：光线、发光、渐变与专属 AI Token 仅用于标示 AI 存在（配合 `AI label` 组件与可解释性弹窗），严禁挪作普通视觉装饰；严格限制边缘光晕扩散幅度以守住对比度。
- **MCP 防幻觉工作流**：环境接入 Carbon MCP 时，必须先逐一核验组件与 Prop 是否真实存在；明确标注依赖包来源（Core / IBM Products / Charts / Labs 实验状态）；严格按指定文件清单输出，不复述工具返回原文。
