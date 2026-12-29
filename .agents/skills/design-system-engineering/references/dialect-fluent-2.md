<!-- last_verified: 2026-12-29 | upstream_anchor: Microsoft Fluent 2 / Fluent UI React v9 -->
# Platform Dialect: Microsoft Fluent 2

适用范围：Windows 11、Microsoft Teams、M365 Copilot 与 Fluent UI React v9 Web 应用。

## Design Philosophy

- 以光、深度、动效、材质与比例组织界面，强调跨桌面与云端办公生态的一致性。
- 在 AI 场景中以"建立恰当信任"为元目标（详细准则见 `references/trusted-ai-ux.md`）。

## Tokens & React v9 Styling

- **两层 Token**：Global -> Alias，开箱支持 light / dark / high-contrast / branded 主题映射。
- **Web 工程实践**：使用 `@fluentui/react-components`、`FluentProvider`（`webLightTheme` / `webDarkTheme`）配合 `makeStyles` 与语义 `tokens`（以官方运行时包提供的 Token 为准，勿依赖非官方社区色值）。
- **禁止脆性覆盖**：严禁硬编码白底或从 DevTools 复制随机生成的 CSS 类名。

## Four Materials Strict Separation

四种材质承担不同交互语义，严禁混用：

- **Solid**：常规不透明内容面。
- **Mica**：不透明材质，采集桌面壁纸微弱色调，窗口失焦时自动退回中性色。仅用于长寿命底层窗体，并兼任窗口焦点状态指示。
- **Acrylic**：半透明毛玻璃，仅用于瞬态轻解散浮层（如菜单、Popover、Flyout）。
- **Smoke**：固定半透明黑色，非模式感知（浅深主题下均为暗遮罩），仅用于模态阻断遮罩。

## Layout, Typography & Interaction

- **栅格与间距**：采用 4px 基准间距与 12 栏 / 文稿 / 混合栅格。第三方 React v9 参考常用 0/2/4/8/12/16/20px 间距与成对 `typographyStyles`（如 Body1 14/20、Caption1 12/16、Subtitle2 16/22、Title3 24/32），勿单独复制字号而丢失行高。
- **键盘与焦点**：`TabList` 采用手动激活以防方向键移动时误切换内容，横向页签文案简短不换行；焦点环推荐使用高对比双层环（如 2px 白 + 2px 品牌色）；控件与面板圆角保持克制分层（社区常见 4px 控件 / 8px 面板）。
