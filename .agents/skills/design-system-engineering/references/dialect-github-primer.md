<!-- last_verified: 2026-12-29 | upstream_anchor: primer/react v38 + primer/primitives -->
# Platform Dialect: GitHub Primer

适用范围：开发者工具、代码协作平台与高信息密度 Web 应用（Primer React v38+ 与 `@primer/primitives`）。

## Design Philosophy

- 务实、代码优先、高度包容且文案直白，不追求消费级炫目营销感。
- 通过类型约束与语义 Token 在编译期与设计期阻断无障碍缺陷。

## Token Architecture & Themes

- **三层架构**：Base -> Functional -> Component/pattern。严禁在业务代码中直接使用 Base 色阶（如 `color-scale-pink-5`）。
- **九套主题切换**：通过 `data-color-mode`（`auto` / `light` / `dark`）、`data-light-theme` 与 `data-dark-theme`（主题名连字符改下划线）切换浅色、深色、色盲与高对比度主题。
- **倒置中性色阶**：前 6 阶（0-5）用于背景（`--bgColor-default` / `--bgColor-muted`），7-8 阶用于边框（step 8 为交互控件最低对比度基准），9-10 阶用于文本与图标（step 9 面向 0-4 阶，step 10 面向 5-6 阶）。
- **色彩配对硬矩阵**：`--bgColor-*-emphasis` 必须配 `--fgColor-onEmphasis`；`--bgColor-*-muted` 必须配对应语义前景；`--bgColor-muted` 上严禁使用 `--fgColor-muted`。8 个语义角色为 `accent` / `success` / `attention` / `danger` / `open` / `closed` / `done` / `sponsors`。
- **色盲与高对比度意识**：在色盲主题中注意区分同色相语义状态（例如将 `done` 与 `upsell` 在明度阶上拉开），避免仅凭色相传达状态。

## Styling, Typography & Layering

- **Primer React v38 样式规约**：严禁使用已移除的 `sx` prop；统一使用 `className` 配合 CSS Modules，并消费 `@primer/primitives` CSS 变量。
- **排版与间距**：使用简写字体 Token（`--text-*-shorthand-*`）同步行高与字重，禁止用 caption 字号排多行正文；多行代码用 `text-codeBlock`，行内代码用 `text-codeInline`；控件间距用 `--control-*`，布局间距用 `--stack-*`。
- **层级与禁用态**：z-index 仅取语义层（`behind` / `default` / `sticky` / `dropdown` / `overlay` / `modal` / `popover` / `skipLink`）并与阴影层级对齐。禁用态保持 `opacity: 1` 并改用 disabled Token，严禁靠降低透明度糊弄。

## API & Empty/Degraded States

- `IconButton` 等纯图标控件强制传入无障碍标签。
- 使用 `Blankslate` 模式处理空状态与降级体验；确知数据存在但加载失败时，严禁伪装成空状态。
