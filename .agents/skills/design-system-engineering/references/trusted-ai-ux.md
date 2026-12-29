<!-- last_verified: 2026-12-29 | upstream_anchor: Microsoft HAX 18 + Google PAIR v2 + Fluent RAI + Carbon for AI -->
# Specialty Module: Trusted AI UX & Calibration

融合 Microsoft HAX 18 条、Google PAIR Guidebook v2、Fluent 2 Responsible AI（0-3 标尺）与 IBM Carbon for AI。AI 是概率性、可能"自信犯错"的工具，目标是设计恰当的有益摩擦以动态校准信任，防止盲信或彻底弃用。

## Four-Stage Human-AI Checklist

### 1. 交互前（Initially / Before Interaction）

- **建立准确心智模型（HAX G1/G2 & PAIR）**：在入口明确说明"能做什么"与"出错边界/局限"，聚焦用户收益而非堆砌模型术语；随使用分阶段按需引导，避免冗长的初始功能清单。
- **AI 身份显性区隔（Fluent RAI Level 3 + Carbon for AI）**：在全部 AI 介入点使用一致徽章或标签（如 `AI label`）与受控光效 Token，视觉上彻底区别于人类头像；严禁以组织架构、雇佣语言或"团队同事"包装 AI。AI 光效与渐变严禁挪作非 AI 装饰。
- **去拟人语调红线（Fluent RAI Level 3）**：持续避免情感、偏好与社交关系措辞（禁用"我觉得""我相信""我很兴奋""我记得你喜欢"），绝不拟人化；仅在 Level 2 允许严格功能性、事实性的第一人称。

### 2. 交互中（During Interaction）

- **上下文时机与嵌入式增强（HAX G3-G6）**：按当前任务时机唤醒，不强行打断；优先嵌入现有工作流而非一律强塞独立聊天框；呈现相关上下文并审视社会规范与偏见风险。
- **Agent 行动审批与记忆透明（Fluent RAI）**：涉及外部写入、发送、删除、扣费等不可逆或高影响动作前，必须提供预览与用户显式批准/拒绝；写入长期记忆时必须告知存了什么、为何存以及如何管理或删除。
- **免责与可核查性**：所有 AI 生成内容附带内容标识或免责提示，并保留可核查依据入口（引用高亮或来源链接）。

### 3. 出错与优雅降级（When Wrong / Graceful Failure）

- **区分两类用户感知错误（PAIR v2 & HAX G7-G11）**：
  - **Context Error（多为真阳性）**：系统按设计运行，但因缺乏解释或违背心智模型而被视为错误 -> 解释触发依据，优化默认假设或引导。
  - **Failstate（多为真阴性）**：触及模型能力边界或低置信度 -> 诚实说明局限并收窄服务范围（Scope when in doubt）。
- **绝无死胡同**：支持一键唤起、一键忽略、就地编辑修正、撤销或回滚 Agent 动作，并始终提供无需 AI 即可完成任务的手动备用路径。

### 4. 随时间演进（Over Time）

- **渐进迭代与细粒度控制（HAX G12-G18）**：支持引用近期上下文但防止单次偶然行为导致过度拟合；能力更新须渐进发布并主动通知；提供细粒度分类反馈并告知后续影响；提供全局开关与"遗忘/关闭"控制。
- **可用性说明**：功能不可用时解释原因与恢复路径，而非仅灰置按钮或提示"不可用"。

## Deliverable Self-Check

交付 AI 交互方案时，同步输出两部分：

1. 交互流程与组件规范（标明非 AI 备用路径、审批/撤销点与可解释性入口）。
2. 按 Fluent RAI 0-3 标尺自评"交互前 AI 存在感"与"语调去拟人度"，未达 Level 3 须附改写定稿。
