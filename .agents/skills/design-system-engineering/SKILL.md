---
name: design-system-engineering
description: 跨设计系统 UI 架构、无障碍工程、Grice 微文案、AI 信任交互与反 AI Slop 审查技能。当用户要求设计或实现前端界面、构建组件库、使用 Apple HIG / GitHub Primer / Material Design 3 / Ant Design v6 / Fluent 2 / IBM Carbon 之一开发页面、优化报错与空状态文案、设计 AI 原生交互与审批流、编写 DESIGN.md 规范，或对现有 UI 做去平庸化（deslop）与无障碍审计时触发。Do NOT use for README/CHANGELOG/Git commits/PR reviews, backend API architecture, or non-UI code refactoring.
license: MIT
metadata:
  version: "1.0.1"
  last_verified: "2026-12-29"
---

# Design System Engineering

以分层上下文工程（Progressive Disclosure）与 Grice 合作准则为骨架，交付结构诚实、高对比度、键盘可达、克制且有明确意图的界面、组件与设计规范，杜绝跨平台串味与千篇一律的 AI 模板。

## When to Use

- 使用 Apple HIG、GitHub Primer、Material Design 3、Ant Design v6、Microsoft Fluent 2 或 IBM Carbon v11 设计与编写 UI 或组件
- 优化界面微文案、按钮标签、表单报错、空状态、破坏性确认或系统降级体验
- 设计包含生成式 AI、Agent 审批、记忆机制或推荐系统的界面与信任校准流程
- 对已生成的界面或组件代码执行反 AI Slop、无障碍（WCAG 2.2 / APCA / WAI-ARIA APG）与规范合规审查
- 为新项目或现有产品编写面向人与 Agent 的 `DESIGN.md` 设计意图文档

## Progressive Disclosure Routing

为防止上下文腐烂（Context Rot）与跨平台视觉串味，严禁一次性加载全部参考文件。按当前任务仅按需读取对应文件：

| 任务场景 | 必读参考文件（单选或按需组合） |
| :--- | :--- |
| Apple 生态（iOS / iPadOS / macOS / visionOS） | `references/dialect-apple-hig.md` |
| GitHub 风格或开发者高密度工具（Primer） | `references/dialect-github-primer.md` |
| Android / Flutter / Google Material 生态（M3E） | `references/dialect-material-3.md` |
| 企业级中后台 React 应用（Ant Design v6） | `references/dialect-ant-design-v6.md` |
| Windows / Teams / M365 生态（Fluent 2） | `references/dialect-fluent-2.md` |
| 企业级多框架与数据密集型系统（IBM Carbon v11） | `references/dialect-ibm-carbon-v11.md` |
| 界面微文案、按钮、报错、空态与降级态 | `references/grice-ux-microcopy.md` |
| AI 原生功能、Agent 审批、可解释性与去拟人语调 | `references/trusted-ai-ux.md` |
| 独立 UI 审查、反 AI Slop 与最小定点修复 | `references/critic-deslop-judge.md` |
| 编写或更新 `DESIGN.md` 规范文档 | `references/design-md-authoring.md` |

## Core Workflow

### 1. 澄清优先（Clarify Before Build）

动笔写代码前，若目标用户、唯一平台方言、框架版本、真实数据状态、允许输出的文件清单或既有品牌规范缺失，先提出最多 5 个高杠杆问题并附简短执行计划，确认后再构建。

### 2. 按需挂载单一方言（Single Dialect Isolation）

依据上表加载唯一匹配的平台方言及所需专项参考文件。严禁混搭不同平台的视觉与交互特征（例如把 Apple Liquid Glass 搬到 Android，或把 Material 涟漪搬到 iOS），以保持平台心智一致。

### 3. 遵循 Grice 四准则执行构建

按"结构 -> 状态 -> 无障碍 -> 视觉润色"顺序交付：

- **质（Quality）**：只引用已查证的组件、Props、Token 与数据。环境含 MCP、DTCG JSON 或源码时必须先查证；无法核实则显式标注 `[UNVERIFIED]`，绝不编造 API 或心算担保对比度。
- **量（Quantity）**：不复述工具原文，不生成未要求的 README、测试或配置文件；输出严格收敛在约定文件清单内。
- **关系（Relation）**：只应用当前任务相关的平台方言与交互模式，紧扣当前步骤与用户目标。
- **方式（Manner）**：用明确枚举值与语义角色替代"高级感/现代/流畅"等空洞形容词；遵守既有代码库的命名与工程惯例。

### 4. 应用跨系统不变量与硬门禁

#### 设计判断与认知预算

- **机制熟悉，实质原创**：复用已验证的导航、控件、手势与反馈惯例（Jakob 定律），把差异化留在核心价值与信息优先级。
- **层级与认知负荷**：遵循 Hick 定律与 Miller 定律，单决策屏主选项控制在 3-5 个，长列表与表单按 3-5 项组块化，复杂选项渐进式揭露；优先用留白与接近性分组，而非堆砌边框与嵌套卡片。
- **表现力预算**：每屏仅赋予 1 个焦点元素（主 CTA 或核心指标）最高视觉张力，其余元素保持冷静；除非品牌明确指定，默认采用语义灰阶搭配 1 组核心强调色。
- **双向取舍（Trade-off Pairs）**：极简不等于抹去输入框边界或错误引导；动效不等于拖慢流转（核心响应目标低于 400ms，较慢加载用匹配终态布局的骨架屏）；复用不等于过早抽象（同类模式出现 3 次以上再抽组件，优先原生 HTML `<button>`、`<select>`、`<details>`）。

#### Token、布局与排版

- **禁止硬编码裸值**：色彩、圆角、字号、间距、阴影、时长与层级（z-index）一律映射至语义层 Token（如 `bg`/`surface`/`text`/`border`/`tone`），禁用基础色阶（如 `blue-500`）或外观命名（用 `tone="danger"` 替代 `color="red"`）。
- **双模式对称**：浅深模式仅切换语义映射，不改动组件逻辑；暗色模式需通过表面明度差或增强阴影维持层级。
- **响应式与逻辑属性**：移动端优先，断点不超过 3 个，优先 flex/grid 自适应；使用 `start`/`end` 与 `inline`/`block` 逻辑属性原生支持 RTL。
- **成对字阶**：使用成对字号与行高预设；正文通常不小于 15-16px（企业密集视图依平台预设），禁止用 caption 字号排多行正文。

#### 无障碍与 API 防误用硬门禁

- **对比度基线**：满足 WCAG 2.2 AA（正文 >= 4.5:1，大字与非文本控件边界 >= 3:1），暗色与细字兼顾感知可读性（APCA 正文参考 Lc 60-75）。无确定性计算工具时，禁止宣称自定义色对已通过验收，须标明待工具验算。
- **状态双线索**：错误、选中、成功、警告须提供至少两种视觉线索（图标、边框、文案或形状），禁止仅靠颜色区分。
- **焦点与键盘**：禁止裸写 `outline: none`；一律使用 `:focus-visible`（推荐双色高对比焦点环）；存在粘性头尾时设置 `scroll-padding-top`/`bottom`，防止焦点被遮蔽（WCAG 2.4.11）。
- **热区与拖拽**：满足目标平台热区标准（Web 最低 24x24 CSS px，触屏推荐 44pt / 48dp，可用 padding 扩大热区）；所有拖拽操作须提供非拖拽单指针替代路径（WCAG 2.5.7）。
- **APG 焦点模型分离**：Dialog 采用 Focus Trap（`aria-modal="true"`、`aria-labelledby`、Esc 关闭、焦点返还触发器）；Menu / Menubar / Tabs 采用 Roving Tabindex（仅一项 `tabindex="0"`，Arrow 键移动，Tab 直接关闭并顺延离开而非锁死）。
- **TypeScript API 防误用**：互斥能力用判别联合类型（如 `href` 与 `onClick` 互斥）；无障碍必选项设为必填（纯图标按钮必传 `label`）；样式逃生口默认封闭或显式加 `UNSAFE_` 前缀；禁用态禁止仅靠 `opacity` 实现。
- **完整交互生命周期**：严禁只交付静态成功态。交互控件与数据视图须覆盖 Rest / Hover / Focus-Visible / Active / Disabled 以及 Loading / Empty / Error / Degraded 状态。

#### 反 AI Slop 默认禁令

除非用户品牌 brief 明确要求，默认禁止以下平庸纹章：

- 泛滥的紫蓝渐变背景、无语义发光按钮与玻璃拟态堆叠
- 把全部内容无差别塞进圆角卡片与等权三栏网格，或大面积居中排版抹平层级
- 标题内对单一单词做斜体或异色强调、滥用全大写标签、堆砌无意义装饰小标
- 桌面端主按钮文案换行（主 CTA 限 1-3 词），或同页出现多个同义不同名的 CTA（同一意图全页只用一个标签）
- 使用 "Submit"、"Click here"、"An error occurred"、"No data" 等空洞或指责用户的文案

### 5. 交付结构化验证锚点与独立审查

禁止输出冗长内心独白。每次构建末尾附精简 `<verification>` 块，仅列四项可核验锚点：

- `assumptions`：关键假设与待工具确认的默认值（含待验算色对）
- `tokens_and_apis_cited`：实际使用的组件/Token 名称及验证来源（MCP / 官方文档 / 用户提供 / `[UNVERIFIED]`）
- `edge_states_covered`：已覆盖的 Loading / Empty / Error / Disabled / RTL / 键盘流与断点
- `trade_offs_and_risks`：本方案的视觉或工程取舍及其潜在副作用

完成初稿后，若需质量把关，加载 `references/critic-deslop-judge.md` 在独立审查步骤中执行三分制（PASS / PARTIAL / FAIL）与 P0-P3 定点修复，避免一边生成一边自我放水。

## Gotchas

- **指令不等于能力**：精确 WCAG/APCA 比值、Bundle 体积、真实组件 Props 与键盘走查必须委托给确定性工具（脚本、TypeScript、axe-core、MCP）或真人复测，绝不靠加重语气"心算担保"。
- **警惕规则过度补丁**：仅针对已验证的问题做最小定点修复，不要因为某次审美偏好推翻用户既有连贯的品牌系统。
- **成熟产品别把 `DESIGN.md` 当唯一真相**：高频发版产品须以 DTCG JSON / MCP / 源码类型为 SSOT，`DESIGN.md` 仅承载设计意图与理由。
