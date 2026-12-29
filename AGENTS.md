# AGENTS.md —— 给接手这个仓库的 AI

这个仓库是 `design-system-engineering` skill 的长期维护工作区。任何 Agent（Antigravity / Gemini / Codex / pi）改它之前先读这份，再读 skill 自带的 `MAINTENANCE.md`。

## 唯一真源与目录

- skill 本体在 `.agents/skills/design-system-engineering/`，**不要在仓库根目录另建副本**。
- `materials/` 只放导入时的原始压缩包，用于比对；不入库。
- 单平台特性只允许出现在 `references/` 里，`SKILL.md` 只放跨平台不变量 + 路由表。

## 修改纪律（与 MAINTENANCE.md 一致）

- Layer 0 `SKILL.md`：< 500 行（现状 108 行）；写新规则要写清「为什么需要」和「放弃了什么」。
- Layer 1 `references/*.md`：一次只动与本次任务相关的方言文件，同步更新文件头的 `last_verified`。
- Layer 2：精确色值 / Props / 对比度留在 DTCG JSON、axe-core、Playwright 等外部 SSOT，不要抄进 Markdown。
- 半年一次消融删减：删掉规则后 `evals/golden-cases.md` 仍稳定通过的，就删。

## 改动后必须跑

```bash
# 1) skill 自带确定性校验（Python 3.12，stdlib only）
cd .agents/skills/design-system-engineering
/c/Matrix/09_Portable_Software/uv/uv.exe run --no-project --python 3.12 python scripts/validate_skill.py

# 2) human-craft 套件硬门（frontmatter 白名单 / 体积 / description 边界 / 无第三方依赖）
cd /d/38_Dev_Projects/human-craft
/c/Matrix/09_Portable_Software/uv/uv.exe run --no-project --python 3.12 python scripts/validate_skills.py
```

两个都过，再更新 `CHANGELOG.md` 与 `SKILL.md` 里的 `metadata.version`（语义化版本），最后提交。

## 提交与推送

- 身份：本机 `Sorel-Verrieres`（`D:/38_Dev_Projects/` 下的仓库由 `~/.gitconfig-sorel` 自动生效，含 SSH 签名）。
- 提交信息用 Conventional Commits，例如 `chore(skill): add human-craft license and notice`。
- 推送前 `git status` 必须干净；不提交 `materials/`、`.venv/`、临时脚本。
- 建仓 / 推送用 `gh`（已登录 Sorel-Verrieres）。**改公开/私有可见性前先问人。**

## 不要做

- 不要为「过 lint」而重写 skill 的领域内容；这是设计系统知识，不是排版练习。
- 不要把 6 个设计系统方言合并成一个文件。
- 不要为了凑 README 而编造未验证的版本号（上游版本以 `references/` 头部的 `last_verified` 为准）。
