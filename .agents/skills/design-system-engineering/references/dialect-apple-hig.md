<!-- last_verified: 2026-12-29 | upstream_anchor: Apple HIG (iOS 26 / WWDC26) -->
# Platform Dialect: Apple HIG

适用范围：iOS 26 / iPadOS / macOS / visionOS 原生界面与跨 Apple 设备体验。

## Design Philosophy

- 遵循 Apple 2026 八大判断原则：Purpose、Agency、Responsibility、Familiarity、Flexibility、Simplicity、Craft、Delight。
- 内容优先，控件悬浮于玻璃层之上。优先采用原生系统组件（SwiftUI / UIKit / AppKit），以自动继承外观、手势与跨设备行为。

## Liquid Glass & Material Rules

- **分层铁律**：Liquid Glass 仅用于导航与控件层（Tab bar、Navigation bar、Toolbar、Partial-height sheet），严禁用于内容层（滑块或开关激活瞬态除外）。
- **变体与色彩**：通用场景默认使用 `regular` 变体；`clear` 变体仅置于视觉丰富背景上方。符号与文本保持单色自适应，将强调色留给极少数主操作按钮背景，避免给多个控件同时上色。玻璃材质上方一律使用系统 vibrant 色确保可读。
- **滚边过渡**：使用 scroll edge effect 实现内容滚入过渡，替代生硬的实心底条；让内容自然延伸至侧栏与工具栏下方。
- **动态外观与无障碍**：即使产品仅以单模式发布，也建议准备浅色与深色双套语义外观；必须响应 Reduce Transparency（退回实色）、Increase Contrast、Reduce Motion 与 Dynamic Type。
- **工程性能参考预算（第三方社区实践，非 Apple 官方硬指标）**：每屏主玻璃层控制在 1 组以内，避免玻璃套玻璃；合成层不超过 4 层，模糊半径参考 iPhone 不超过 40px、iPad 与 Mac 不超过 60px，镜面高光位移不超过 6px。

## Layout, Units & Platform Conventions

- 使用抽象单位 `pt`（适配 @2x/@3x），触控目标建议不小于 44x44 pt。
- 遵循硬件与软件同心圆几何关系以及各平台原生导航惯例（如 iOS 26 搜索独立置于 Tab bar），并支持 RTL 镜像。
- visionOS 界面将核心内容置于舒适视野范围内，优先采用间接视线配合捏合手势。
