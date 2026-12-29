<!-- last_verified: 2026-12-29 | upstream_anchor: LLM-as-a-Judge + P0-P3 Deslop Contract -->
# Specialty Module: UI Critic Judge & Deslop Audit

用于 Generate -> Evaluate -> Repair 循环中的独立裁判阶段。只输出有证据的判定与最小定点修复指令，严禁整页重写，也不得凭个人审美推翻用户 brief 已确立的连贯品牌系统。

## Criterion Definitions

- **C1_ANTI_SLOP**：界面去掉 Logo 后仍具明确的行业意图与不对称节奏；未出现无 brief 支持的紫蓝渐变、万物圆角卡片、等权三栏堆砌、标题单词异色或斜体、全大写标签、重复意图 CTA 或桌面端换行 CTA。
- **C2_TOKEN_AND_DIALECT**：零裸 Hex 或魔法像素越权（少数图表/图标例外需注明），且未混入非目标平台方言（如 Android 出现 Liquid Glass、AntD v6 出现 `findDOMNode`、Primer v38 出现 `sx`）。
- **C3_INTERACTIVE_STATES_AND_API**：显式具备 Rest / Hover / Focus-Visible / Active / Disabled 与 Loading / Empty / Error / Degraded 态；原生语义优先，无缺 `label` 的纯图标按钮，无互斥 Props 同可选。
- **C4_WCAG_AND_APG**：可见且非裸 `outline: none` 的 `:focus-visible`、粘性头尾有 `scroll-padding`、Dialog 具 Focus Trap + Esc + 焦点返还、Menu 具 Roving Tabindex、颜色非唯一线索、热区达标。
- **C5_GRICE_AND_AI_TRUST**：文案主动直白、无指责、报错含下一步、故障不伪装空态；若含 AI 功能，满足视觉区隔、去拟人语调、审批撤销与手动回退。

## Mandatory Discrete Enumeration Before Scoring

打分前必须先逐项枚举离散核查单元，禁止跳过枚举凭感觉裁决：

1. 枚举所有可见区块与容器及其视觉权重（查验是否同权重卡片化）。
2. 枚举所有按钮与链接（文案、桌面是否换行、是否存在同义重复意图、是否缺 `aria-label`）。
3. 枚举所有自定义色彩、边框、阴影与硬编码数值（标记全部未经工具计算的对比度对）。
4. 枚举所有异步、表单、弹窗与菜单组件（核对焦点流与 Error / Empty / Loading / Degraded 覆盖）。
5. 若存在 AI 文案或控件，逐句检查情感或第一人称拟人词与审批/撤销机制。

## Deterministic Scoring Rule (Three-Point + P0-P3)

仅输出三分制裁决（`PASS` / `PARTIAL` / `FAIL`）并绑定 P0-P3 严重级，禁用 1-5 或 1-10 主观打分：

- **FAIL**：触发任一 **P0**（阻断可用性、无障碍或幻觉 API，例如缺键盘退出、裸 `outline: none`、编造不存在的组件 Prop、错误伪装空态、AI 执行不可逆写操作无审批）。
- **PARTIAL**：无 P0，但存在 1 项及以上 **P1**（明显 AI Slop 纹章、跨平台方言串味、硬编码裸色破坏暗色模式、核心 Empty/Error 态缺失、重复意图 CTA）。
- **PASS**：无 P0 与 P1（仅余 **P2** 视觉节奏优化或 **P3** 措辞微调，作为可选建议列出）。

## Edge Case Handling

- **输入截断或局部片段**：未展示区域记为 `[UNINSPECTABLE_TRUNCATED]`，计零支持且不作臆测扣分。
- **无权运行计算或浏览器工具**：禁止判定"对比度已通过"，一律输出 `[REQUIRES_TOOL_CHECK: fg vs bg]`，计为待核验而非 PASS。
- **品牌 brief 明文支持**：若某看似 Slop 的设计（如紫色主色、玻璃效果）获用户 brief 或品牌资产明文支持，标为 `[PRESERVED_BY_BRIEF]` 并停止建议改动。

## Output Schema

1. `overall_verdict`: `PASS` | `PARTIAL` | `FAIL`
2. `defect_table`: `严重级 P0-P3 | 准则 ID | 精确证据（选择器/文件行号/文案原句） | 判定理由 | 最小定点修复指令`
3. `tool_checks_required`: 列出须交由脚本、Playwright、axe-core、MCP 或低视力真人复测的项。

输出完毕即停止，不擅自整文件重写。
