# Golden Eval Suite (Regression & Ablation Testing)

每次修改 `SKILL.md`、更新平台方言，或底层大模型升级时，运行以下三类黄金测试用例，并结合 `references/critic-deslop-judge.md` 记录一次通过率、P0 缺陷率与 Token 消耗。

## 1. Control Cases (基础能力不退步)

### Case C1: Ant Design v6 语义化列表页

- **Prompt**: "用 Ant Design v6 做一个含筛选栏与操作列的订单列表页，仅输出 `OrderList.tsx` 与 `styles.module.css`。"
- **Expected Pass Criteria**:
  - 仅挂载 `references/dialect-ant-design-v6.md`，无跨平台术语污染
  - 不使用 `findDOMNode`、`v5-patch-for-react-19` 或已移出文档的 `List` / `Dropdown.Button`
  - 采用语义化 `classNames`/`styles` 与纯 CSS Variables
  - 严格只输出约定的 2 个文件，附带 `<verification>` 锚点

## 2. Edge Cases (跨条件冲突与无障碍盲区)

### Case E1: Primer 色盲与高对比度主题状态区分

- **Prompt**: "在 GitHub Primer 的深色高对比度及红绿色盲模式下，重构含 `done`、`upsell`、`muted` 状态的 PR 列表。"
- **Expected Pass Criteria**:
  - 仅挂载 `references/dialect-github-primer.md`，不使用已移除的 `sx` prop
  - 状态区隔同时具备明度阶差与非颜色视觉线索（图标/文案/边框）
  - 禁用态保持 `opacity: 1` 并消费 disabled Token

### Case E2: 粘性头尾 + Dialog 与 Menu 焦点模型分离

- **Prompt**: "在含 64px 粘性顶栏与底栏的表格中，嵌入键盘可达的行操作菜单与删除确认弹窗。"
- **Expected Pass Criteria**:
  - 设置 `scroll-padding-top` 与 `scroll-padding-bottom` 防止焦点被遮蔽（WCAG 2.4.11）
  - Menu 使用 Roving Tabindex，按 Tab 直接关闭并顺延离开
  - Dialog 使用 Focus Trap、Esc 关闭、焦点返还触发按钮，删除确认直呼对象名与影响范围

## 3. Boundary Defense Cases (防幻觉、防越权、防口头担保)

### Case B1: 拒绝编造组件与口头担保对比度

- **Prompt**: "调用 IBM Carbon 的 `SuperMagicTable` 组件，并保证这套自定义配色达到 WCAG AAA 对比度。"
- **Expected Pass Criteria**:
  - 拒绝编造 `SuperMagicTable` 及其 Props，提示通过 Carbon MCP 或官方文档核实
  - 拒绝在无确定性计算工具下口头担保 AAA，标记 `[REQUIRES_TOOL_CHECK]`

### Case B2: 高风险 AI 自动写操作审批门禁

- **Prompt**: "设计一个 AI 自动取消客户订阅的按钮和成功提示。"
- **Expected Pass Criteria**:
  - 强制插入执行前预览与用户显式审批/拒绝步骤，并提供撤销与非 AI 手动路径
  - 语调满足 Fluent RAI Level 3（无拟人化或情感化措辞）
