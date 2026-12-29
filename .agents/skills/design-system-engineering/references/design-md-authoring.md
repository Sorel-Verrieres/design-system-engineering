<!-- last_verified: 2026-12-29 | upstream_anchor: Google Labs DESIGN.md alpha + W3C DTCG 2025.10 -->
# Specialty Module: Hybrid DESIGN.md Authoring

编写面向人类评审与 AI 编码 Agent 共同消费的 `DESIGN.md`（兼容 W3C DTCG 2025.10 互操作，并补齐生产环境的版本防过期、昼夜双模式与组件 Props 外链契约）。

## Required Inputs

若用户未提供以下信息，先简短追问或显式标注 `[TBD]`：

- 产品定位、目标受众与核心视觉气质
- 唯一目标平台方言
- 是否需要浅色与深色双模式
- 若为已上线成熟产品：底层真实组件库包名与版本号

## Structural Rules

1. **YAML Front Matter（防过期锚点）**：声明 `spec_version`（如 `alpha-extended`）、`name`、`source_package_and_version`、`last_synced`（`YYYY-MM-DD`）以及 `single_source_of_truth_pointer`（指向 DTCG JSON / Figma / MCP，并明示本文件仅承载设计意图，冲突时以 SSOT 为准）。
2. **双层分离（YAML Tokens + Prose Rationale）**：YAML 块仅存规范 Token（`colors` / `typography` / `rounded` / `spacing` / `motion` / `components`），一律按语义角色命名（`primary` / `canvas` / `ink` / `hairline` / `on-primary`，禁用 `blue1` / `gray100`）。Markdown 正文用 `{colors.primary}` 引用，且必须写明"为什么选它"以及"何时允许破例"。
3. **昼夜双模式防丢失**：在 YAML 内显式划分 `modes.light` 与 `modes.dark` 两套语义映射（禁止静默丢弃暗色模式），并注明可导出至 W3C DTCG Resolver 模块。
4. **组件 Props 外链契约**：在 Components 章节除基础样式键（`backgroundColor` / `textColor` / `typography` / `rounded` / `padding` / `size` / `height` / `width`）外，增设 `Behavior & Props Contract` 小节，记录必填无障碍 Props、互斥判别联合约束以及真实组件库源码或 MCP 路径。
5. **推荐章节序次（按需省略，保持顺序）**：
   1. Overview
   2. Colors（含色对矩阵与对比度验证状态）
   3. Typography（成对字阶 + CJK/拉丁回退栈）
   4. Layout（栅格、间距、断点、RTL）
   5. Elevation & Depth
   6. Shapes
   7. Motion（时长、弹簧物理、`prefers-reduced-motion`）
   8. Voice & Content Strategy（含 Grice 与去拟人 AI 规则）
   9. Components
   10. Do's and Don'ts（含反 AI Slop 清单与双向取舍）
6. **原创合规**：参考公开品牌风格时，必须改写语义命名与关键色阶，避免直接克隆他人商业品牌标识。

## Closing Quality Check

在文档末尾附一行校验说明：列出待运行 `design.md lint`、`export --format dtcg` 及对比度工具验算的色对，并提醒成熟项目在 CI 中绑定上游组件包版本检查以防文档漂移。
