# design-system-engineering

跨设计系统 UI 架构 / 无障碍工程 / Grice 微文案 / AI 信任交互 / 反 AI Slop 审查 skill 的**长期维护工作区**。
本仓库只做一件事：把这个 skill 按 human-craft 工程标准整理干净，之后由 Google 系 Agent（Antigravity 等）长期维护并推送到 GitHub。

---

## 目录

```
design-system-engineering/
├─ .agents/skills/design-system-engineering/   ← skill 本体（唯一真源，纳入 Git）
│   ├─ SKILL.md              入口，108 行；只放跨平台不变量 + 路由表
│   ├─ references/           10 个按需加载的方言/专项文件
│   ├─ scripts/validate_skill.py   确定性校验（stdlib only）
│   ├─ evals/golden-cases.md 黄金回归用例
│   ├─ MAINTENANCE.md        分层修改纪律 + 半年消融删减
│   └─ CHANGELOG.md
├─ materials/                原始压缩包留档（不入库，见 .gitignore）
├─ AGENTS.md                 给任何接手 AI 的维护守则
└─ README.md
```

## 现状

| 项 | 状态 |
|---|---|
| 导入 | 2026-12-29，来自 `design-system-engineering-skill.zip`（v1.0.0，`last_verified: 2026-12-29`） |
| 本地校验 | `uv run --no-project --python 3.12 python scripts/validate_skill.py` → **OK**（SKILL.md 108 行 / 10 个路由引用） |
| 本地修的一个 bug | `scripts/validate_skill.py:51` 正则引号未闭合导致语法错误，已改为单引号外壳（原包仍在 `materials/` 可比对） |
| human-craft 合规 | **未做**（缺 LICENSE / NOTICE / plugin.json 等，见下） |
| GitHub | 未建仓、未推送 |

## 待办（交给 Antigravity 执行，提示词见 `PROMPT_FOR_ANTIGRAVITY.md`）

1. 按 human-craft 标准补工程卫生：LICENSE、NOTICE、`.gitattributes`、`.gitignore` 收敛、README（含 zh-Hans/zh-Hant 若沿用该套）。
2. 对齐 human-craft 的硬门：`scripts/validate_skills.py` 的 frontmatter 白名单（仅 6 个字段）、`SKILL.md` ≤500 行 / ≤20KB、description 独占边界 `Do NOT use for …`、`scripts/` 与 `references/` 无第三方依赖、无 `../` 上跳。
3. 跑通两个校验器 + `evals/golden-cases.md` 回归，无回归再改 `metadata.version` 与 `CHANGELOG.md`。
4. 建 GitHub 仓库并推送（本机身份 `Sorel-Verrieres`，`gh` 已登录、SSH key 已配）。

## 本地命令

```bash
cd .agents/skills/design-system-engineering
/c/Matrix/09_Portable_Software/uv/uv.exe run --no-project --python 3.12 python scripts/validate_skill.py

# human-craft 套件校验（对 human-craft 仓库自身，或用 --root 指到含 .agents/skills 的目录）
cd /d/38_Dev_Projects/human-craft && python scripts/validate_skills.py
```
