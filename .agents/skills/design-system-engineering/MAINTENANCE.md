# Skill Maintenance & Governance Protocol

本技能遵循"代码级版本管理 + 渐进式揭露 + 定期消融瘦身"的长期维护原则，防止规则越补越厚导致 Context Rot 或新模型退步（Broken Prompt Paradox）。

## 1. 本地部署位置

将整个 `design-system-engineering/` 目录放入你的 Git 仓库或对应 Agent 的 skills 目录：

- **项目级共享（推荐，纳入 Git）**：`.agents/skills/design-system-engineering/` 或 `.claude/skills/design-system-engineering/`
- **个人全局目录**：`~/.claude/skills/design-system-engineering/`（或你所用 CLI/IDE 指定的用户 skills 路径）

## 2. 分层修改纪律（Modification Boundaries）

- **Layer 0 (`SKILL.md`)**：只存放跨平台不变量、Grice 流程与路由表。保持在 **200 行以内**（硬上限 500 行）。任何单平台特性严禁写入 `SKILL.md`。
- **Layer 1 (`references/*.md`)**：每个平台方言与专项模块相互隔离。上游升级（例如 Primer v39、Carbon v12、Ant Design v7）时，只更新对应的单个参考文件，并同步更新文件头部的 `last_verified` 与 `upstream_anchor`。
- **Layer 2（外部工具与 SSOT）**：精确色值、对比度、组件 Props 永远留在 DTCG JSON、TypeScript 类型、axe-core、Playwright 与 MCP 中，不抄写进 Markdown。

## 3. 每次变更前的 3 步检查

1. **写明理由（Rule Rationale）**：新增任何规则时，在 commit message 或正文写清"为何需要"及"取舍另一面"，禁止堆砌无上下文的"永远不要..."补丁。
2. **运行确定性校验**：

```bash
python3 scripts/validate_skill.py
```

3. **跑黄金回归测试**：使用 `evals/golden-cases.md` 检验控制案例、边际案例与边界防御案例，无回归后再合入并更新 `CHANGELOG.md` 与 `SKILL.md` 中的 `metadata.version`。

## 4. 半年一次的消融删减（Ablation Pruning）

每当主力模型大版本更新或每满 6 个月（`validate_skill.py` 会对超过 180 天的 `last_verified` 发出提醒）：

- 逐条检查防御性约束：如果删掉某条规则后，模型在 `evals/golden-cases.md` 上依然稳定通过，则果断删除该规则，释放上下文预算。
- 核对六大设计系统与 W3C DTCG / `DESIGN.md` 的最新稳定版本，淘汰已过时的版本迁移提示。
