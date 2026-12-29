# Changelog

All notable changes to `design-system-engineering` are documented here.

## [1.0.1] - 2026-12-29

### Changed

- Align `SKILL.md` frontmatter with human-craft / Agent Skills open-standard hard gates: add `license: MIT` and explicit `Do NOT use for ...` exclusivity boundary in `description` (no behavior change).
- Add repository engineering hygiene files matching human-craft layout: `LICENSE` (MIT), `NOTICE`, `.gitattributes` (LF enforcement), converged `.gitignore`, `plugin.json`, and `.claude-plugin/plugin.json`.

## [1.0.0] - 2026-12-29

### Added

- Layer 0 核心宪章 `SKILL.md`（Grice 合作准则、WCAG 2.2 / APG 硬门禁、反 AI Slop 默认禁令、结构化验证锚点与渐进式路由表）
- Layer 1 六大平台方言独立参考模块：Apple HIG、GitHub Primer、Material Design 3、Ant Design v6、Microsoft Fluent 2、IBM Carbon v11
- Layer 1 四大专项参考模块：Grice 微文案、Trusted AI UX、Critic Judge & Deslop、Hybrid `DESIGN.md` Authoring
- 长期维护基础设施：`scripts/validate_skill.py` 确定性校验脚本、`evals/golden-cases.md` 黄金回归测试集与 `MAINTENANCE.md` 治理规程
