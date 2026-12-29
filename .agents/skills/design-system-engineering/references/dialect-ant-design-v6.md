<!-- last_verified: 2026-12-29 | upstream_anchor: Ant Design v6.0+ (React 18/19) -->
# Platform Dialect: Ant Design v6

适用范围：中后台系统与企业级 React Web 应用（Ant Design v6，React 18+/19）。

## Design Philosophy

- **Natural（自然）**：贴合用户行为直觉，借助数据分析与智能辅助减少无效操作。
- **Certain（确定）**：以模块化、克制与面向对象规则降低多人协作熵。
- **Meaningful（有意义）**：提供清晰的目标指引、即时反馈与心流匹配。

## Engineering & Runtime Baseline

- **技术基线**：React 最低版本 18（推荐 19，官方 dist 启用 React Compiler）；已移除 IE 支持、移除 `v5-patch-for-react-19` 与 `findDOMNode` 兼容逻辑。
- **弃用文档组件提醒**：`List`、`Dropdown.Button` 与 `BackTop` 在 v6 中已移除文档（虽保留运行兼容），新代码勿主动选用。

## Tokens & Pure CSS Variables

- **三级 Token**：`SeedToken` -> `MapToken` -> `AliasToken`，统一经 `ConfigProvider` 与 Token 管理主题。
- **默认纯 CSS Variables**：`@ant-design/cssinjs` 默认以固定 CSS 变量名运行，锁定样式 Hash，避免主题切换时触发昂贵的 JS 序列化与重渲染。
- **SSR 与防闪烁**：零运行时或静态页场景搭配 `@ant-design/static-style-extract`，并通过应用级 Hash（隔离微前端）或自定义 Hash 防止静态页 FOUC。

## Semantic Styling & RTL

- **全量语义化 DOM**：拒绝通过 hack 覆写内部类名或堆砌 `wrapClassName` 类碎片 props；一律使用组件级语义化 `classNames` 与 `styles`（支持函数式 `({ props }) => ...` 动态生成），可直接与 Tailwind CSS 原子类混用。
- **视觉新能力**：按需使用 v6 的 Mask Blur 背景、抽屉缩放与 Tooltip 平移滑动等原生能力，保持动效克制。
- **RTL 原生支持**：布局与对齐统一使用 `start` / `end` 等逻辑位置 API，避免硬编码 `left` / `right`。
