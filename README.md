# math-modeling-problem-analysis

一个 [Claude Code 技能（skill）](https://docs.anthropic.com/en/docs/claude-code/skills)：给它一道数学建模竞赛题（PDF），它产出一份 **O 奖（Outstanding Winner）水准的中文审题拆解报告**。

适用于国赛 CUMCM、美赛 MCM/ICM 及其他数模比赛。

## 它能做什么

数模比赛的成败一半在审题。这个技能像教练带队员读题一样，把题目读透、拆清，让队伍拿着报告就能直接分工开工：

- **MECE 逐问拆解**：每个大问不重不漏地拆成可独立分配给一名队员的子问题，区分"题目明确要求"与"隐含步骤"（新手最容易漏的部分）；
- **四点解读**：每个子问题说清"在问什么 / 需要什么 / 答案长什么样 / 难点在哪"，难点指出数学本质（病态反演？组合优化？小样本不确定性量化？）而非泛泛之谈；
- **逻辑关系图**：各问之间是递进、并列还是约束升级，指出全局瓶颈，给出解题顺序与分工建议；
- **O 奖视角**：预判本题的 O 奖分水岭（H/M 与 O 的分野在哪）、2–3 处亮点机会、以及最终论文的故事线；
- **自动归档**：分析报告自动保存为与题目 PDF 同目录、同名的 `<文件名>_问题分析.md`，重复分析时递增 `_v2`、`_v3` 版本号，不覆盖旧版。

## 安装

把整个文件夹复制到 Claude Code 的技能目录即可：

```bash
# Windows
xcopy /E /I math-modeling-problem-analysis "%USERPROFILE%\.claude\skills\math-modeling-problem-analysis"

# macOS / Linux
cp -r math-modeling-problem-analysis ~/.claude/skills/
```

**依赖**：`pip install pypdf openpyxl`（供 `scripts/` 下的转换脚本使用）

## 使用

把题目 PDF（及数据附件，放在同一目录或 `附件/` 子目录）放好，然后对 Claude 说：

> 帮我分析一下这道数模题：`<PDF 路径>`

技能会自动：

1. 用 `scripts/pdf_to_md.py` 把题目 PDF 转成 Markdown 再读取（直接读 PDF 会触发 API 400 错误）；
2. 扫描题目所在目录，发现 `.xlsx` 附件时用 `scripts/xlsx_to_md.py` 生成概览（不占用上下文读全量数据）；
3. 在对话中输出完整审题报告，并保存到题目旁边的 `<文件名>_问题分析.md`。

## 文件结构

```
├── SKILL.md               # 技能说明书（工作流程、拆解原则、输出模板、落盘规则）
└── scripts/
    ├── pdf_to_md.py       # 题目 PDF → Markdown（只提文字，稳定不报错）
    └── xlsx_to_md.py      # xlsx 附件 → 概览 md + 全量 CSV（存 <附件名>_data/）
```

## 示例输出

对 2026 美赛 MCM C 题（Data With The Stars）的分析报告结构：

1. 情境与背景理解
2. 任务总览（表格）
3. 逐问拆解（每个子问题四点解读 + 本问小结）
4. 问题间的逻辑关系（含全局瓶颈与分工建议）
5. 审题提醒（隐含要求、歧义点、踩坑点）
6. O 奖视角：分水岭与亮点机会

## 注意

- 报告全程中文，即使题目是英文（分析是给队伍内部讨论用的）；
- 技能只做**审题**，不展开具体模型推导、算法实现或代码方案；
- 信息不足时（如缺数据附件）会如实标注"待核实"，不会编造。
