<!-- last_verified: 2026-12-29 | upstream_anchor: Material 3 Expressive / Compose M3 1.5.0 -->
# Platform Dialect: Google Material Design 3 & M3 Expressive

适用范围：Android（Compose M3 1.5.0+）、Flutter 与 Material Web 应用。

## Design Philosophy

- 可主题化、个性化与情感驱动，通过动态色彩、强调字体与弹性动效表达品牌气质。
- **表现力预算**：避免把所有视觉旋钮同时拧到最大。每屏仅给 1 个核心焦点元素赋予高张力形状、强调色或 Emphasized 字阶，其余元素保持克制。

## Tokens, Color & State Layers

- **三层架构**：Reference -> System（`md.sys.*`）-> Component。基于 HCT 色彩空间从单一 seed color 衍生 5 组关键色（`primary` / `secondary` / `tertiary` / `neutral` / `neutral variant`）。
- **状态层精确值**：状态层位于 container 与 content 之间，取 content（`on-*`）色，同一时刻最多叠加 1 层：Hover +8%、Focus +10%、Press +10%、Drag +16% 不透明度。
- **热区与状态层尺寸**：状态层标准尺寸 40dp，交互触控热区不小于 48x48dp。
- **高度与遮罩**：采用 6 级相对高度（0 至 +5，静息占 0 至 +3，交互态占 +4/+5；社区常映射为 0/1/3/6/8/12 dp）。优先以 tonal surface 色调差分离层叠容器，必要时辅以阴影或 32% 不透明度 scrim 遮罩。

## Typography, Shapes & Dual-Spring Motion

- **单位纪律**：布局与尺寸用 `dp`，字号用 `sp`（严禁用 `sp` 设定布局，字号不小于 10sp）。
- **成对字阶**：15 种基础字阶在 M3 Expressive 中成对扩展为 30 种（含 `*Emphasized` 强调变体，支持可变字体轴）。
- **形状库与形变**：按需使用 35 种内置形状及其形变动画。
- **双弹簧物理**：空间位移与形状形变使用 **Spatial Springs**；色彩与透明度过渡使用 **Effects Springs**，严禁让色彩变化产生弹性过冲。

## Components & Adaptive Layout

- 按钮提供 5 类变体：`elevated` / `filled` / `tonal` / `outlined` / `text`；其中 `ToggleButton` 禁止使用 `text` 变体。
- 大屏、平板与折叠屏优先采用 Canonical Layouts，避免简单拉伸手机端布局。
