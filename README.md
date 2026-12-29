# design-system-engineering

跨设计系统 UI 架构 / 无障碍工程 / Grice 微文案 / AI 信任交互 / 反 AI Slop 审查 skill 的**长期维护工作区**。
本仓库已按 human-craft 工程标准补齐许可证、LF 约束、清单文件与结构硬门，唯一真源位于 `.agents/skills/design-system-engineering/`。

---

## 目录

```
design-system-engineering/
├─ .agents/skills/design-system-engineering/   ← skill 本体（唯一真源，纳入 Git）
│   ├─ SKILL.md              入口，109 行；只放跨平台不变量 + 路由表
│   ├─ references/           10 个按需加载的方言/专项文件
│   ├─ scripts/validate_skill.py   确定性校验（stdlib only）
│   ├─ evals/golden-cases.md 黄金回归用例
│   ├─ MAINTENANCE.md        分层修改纪律 + 半年消融删减
│   └─ CHANGELOG.md
├─ .claude-plugin/plugin.json   Claude Code 插件清单
├─ plugin.json                  Agent Plugins 清单
├─ LICENSE                      MIT 许可证
├─ NOTICE                       净室声明与上游规范致谢
├─ .gitattributes               统一 LF 行尾约束
├─ .gitignore                   忽略缓存、临时文件与 materials/
├─ materials/                   原始压缩包留档（不入库，见 .gitignore）
├─ AGENTS.md                    给任何接手 AI 的维护守则
└─ README.md
```

## 现状

| 项 | 状态 |
|---|---|
| 版本 | `1.0.1`（`last_verified: 2026-12-29`，相对导入版 `1.0.0` 无行为变更） |
| 本地校验 | `scripts/validate_skill.py` → **OK** |
| human-craft 合规 | 已对齐 frontmatter 6 字段白名单、`license: MIT`、`Do NOT use for` 独占边界、`SKILL.md` 体积预算、零第三方依赖、无 `../` 上跳，补齐 `LICENSE` / `NOTICE` / `.gitattributes` / `plugin.json` / `.claude-plugin/plugin.json` |
| 本地修的一个 bug | `scripts/validate_skill.py:51` 正则引号未闭合导致语法错误，已改为单引号外壳（原包仍在 `materials/` 可比对） |
| GitHub | `Sorel-Verrieres/design-system-engineering`（private） |

## 本地命令

```powershell
# 1) skill 自带确定性校验（Python 3.12，stdlib only）
cd .agents\skills\design-system-engineering
C:\Matrix\09_Portable_Software\uv\uv.exe run --no-project --python 3.12 python scripts\validate_skill.py

# 2) human-craft 套件校验（校验 human-craft 仓库自身基线）
cd D:\38_Dev_Projects\human-craft
C:\Matrix\09_Portable_Software\uv\uv.exe run --no-project --python 3.12 python scripts\validate_skills.py
```

## 许可证

MIT License，详见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)。
