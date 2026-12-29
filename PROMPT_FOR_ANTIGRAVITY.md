# 提示词：交给 Antigravity（复制整段）

```
你接手一个本机工作区：D:\38_Dev_Projects\design-system-engineering
（skill 本体在 .agents\skills\design-system-engineering\，已 git init 并有一次导入提交。）

任务：按 human-craft 的工程标准把这个 skill 加工好，然后以本机身份推送到 GitHub。

步骤：
1. 先读这三个文件，别跳：
   - D:\38_Dev_Projects\design-system-engineering\AGENTS.md（维护守则）
   - D:\38_Dev_Projects\design-system-engineering\README.md（现状与待办）
   - .agents\skills\design-system-engineering\ 下的 SKILL.md、MAINTENANCE.md、CHANGELOG.md
2. 以 D:\38_Dev_Projects\human-craft 为范本（看它的 .agents\skills\human-craft-* 的工程卫生、
   scripts\validate_skills.py 的硬门、README 三语版、plugin.json / .claude-plugin 布局），
   给本仓库补齐工程文件：LICENSE、NOTICE、.gitattributes（统一 LF）、.gitignore 收敛、
   README（如需中文繁体版可加），以及 skill 侧缺失的同类文件。
3. 对齐 human-craft 硬门：
   - SKILL.md frontmatter 只允许 name / description / license / compatibility / metadata / allowed-tools；
   - name 必须等于所在目录名；SKILL.md < 500 行且 < 20 KB；
   - description 必须带独占边界（"Do NOT use for ..."）；
   - scripts\ 与 references\ 不得 import 第三方库、不得出现 ../ 上跳。
4. 跑两个校验器（本机没有系统 Python，用 uv）：
   cd .agents\skills\design-system-engineering
   C:\Matrix\09_Portable_Software\uv\uv.exe run --no-project --python 3.12 python scripts\validate_skill.py
   cd D:\38_Dev_Projects\human-craft
   C:\Matrix\09_Portable_Software\uv\uv.exe run --no-project --python 3.12 python scripts\validate_skills.py
   若 human-craft 的校验器只认 .agents/skills/human-craft-*，就加 --root 指到本仓库，
   并在报告里写清为什么换了参数。
5. 用 evals\golden-cases.md 跑回归；有实质改动就更新 CHANGELOG.md 和 SKILL.md 的
   metadata.version（语义化版本），没改动就只写一句 "no behavior change"。
6. 提交（Conventional Commits）并推送：
   - 身份：Sorel-Verrieres（仓库在 D:\38_Dev_Projects 下，~/.gitconfig-sorel 自动生效）
   - gh 已登录 Sorel-Verrieres；先 `gh repo view Sorel-Verrieres/design-system-engineering`，
     不存在就 `gh repo create Sorel-Verrieres/design-system-engineering --private --source . --push`
   - 可见性默认 private，想改 public 先问我
7. 收尾报告：改了哪些文件、两个校验器的实际输出、提交 hash、仓库地址。

约束（别越界）：
- 不要重写 skill 的领域内容（设计系统知识本身是对的，只做工程卫生与合规）。
- 不要把 6 个设计系统方言文件合并成一个。
- 不要提交 materials\（原始压缩包，已 gitignore）。
- 不要为了过 lint 删规则；要删必须走 MAINTENANCE.md 的消融流程并在 CHANGELOG 写明理由。
- 本机脚本 scripts\validate_skill.py 第 51 行我已修过一个引号未闭合的语法错误，
  别改回去；原包在 materials\design-system-engineering-skill.zip 可对照。
```
