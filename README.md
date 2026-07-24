<h1 align="center">
  🩺 Family Doctor Agent Skill 3.0
</h1>

<p align="center">
  <b>让 Agent 现查现证、持久化档案、换窗口秒接手的健康管理方法层</b>
</p>

<p align="center">
  <a href="https://github.com/topics/ai-agent"><img src="https://img.shields.io/badge/AI--Agent-Protocol%20Layer-blueviolet?style=for-the-badge&logo=openai" alt="AI Agent Protocol Layer"></a>
  <a href="https://python.org"><img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"></a>
  <a href="README_EN.md"><img src="https://img.shields.io/badge/Language-English-orange?style=for-the-badge" alt="English README"></a>
</p>

---

## 💡 这是什么？

Family Doctor Agent Skill **不是医学知识库**，而是一套约束 Agent 工作方式的协议层：

1. **怎么查资料**：涉及剂量、安全、相互作用、指南和时效性结论时，实时检索最新权威来源，标注来源、日期和链接，不凭记忆下结论。
2. **怎么存病人数据**：用本地 Markdown 模板保存成员身份、时间轴、现用干预、SOAP 和 SBAR，保留日期与来源。
3. **怎么跨窗口接手**：每次新对话先读取 `member_index.md`，再按清单展开档案，让 Agent 快速重建全貌，病人不必重复输入。

医学知识会更新，模型也可能犯错；本项目因此不把医学事实写死在仓库里。它只提供协议、数据结构、审计流程和严谨计算器。

## 🏛️ 工作管线

```mermaid
flowchart TD
    A[新会话 / 用户问题 / 报告或照片] --> S0[Stage 0: 读取 member_index.md<br/>挂载本地档案全貌]
    S0 --> S1[Stage 1: 意图分类与研究计划<br/>不挂载医学知识库]
    S1 --> S2[Stage 2: 实时取证<br/>权威来源 + 日期 + 链接]
    S2 --> S3[Stage 3: 三维流程审计<br/>问题清单 + 计算器]
    S3 --> S35[Stage 3.5: 交付前自审<br/>来源/数值/一致性/红队/红旗]
    S35 --> S4[Stage 4: 患者版 + SBAR<br/>带时间戳写回并更新 Index]
    S4 --> A
```

五类意图（临床、身体保健与营养、认知与学习、健身训练、全生命周期）只用于规划“要研究什么”，不是知识库目录，也不代表固定疾病清单。

## 🔥 核心能力

### 1. 现查现证

[`resources/protocols/evidence_sourcing.md`](resources/protocols/evidence_sourcing.md) 规定：

* 哪些问题必须联网查证；
* 权威指南、官方机构、系统综述和原始研究的优先级；
* 每条关键结论的来源、日期和链接格式；
* 证据不足或冲突时如何表达不确定性；
* 不把查到的医学事实固化为仓库知识。

### 2. 本地持久化与开窗即读

每位成员目录都以 [`member_index.md`](resources/templates/member_index.md) 作为入口。Index 指向成员档案卡、健康时间轴、现用干预、SOAP 和 SBAR 文件，并记录最后更新时间、未决问题和下次复查。

推荐的会话顺序：

```text
member_index.md
  → family_member_profile.md + active_interventions.md
  → 按问题展开 health_timeline_log.md / SOAP / SBAR
  → 研究、计算、输出
  → 写回档案并更新 member_index.md
```

### 3. 严谨数值计算

所有体检数据、单位换算、用药剂量、肾功能、营养、代谢和风险指数都应调用：

```bash
python scripts/clinical_calculator.py
```

当前计算器包括：

* `calculate_egfr`
* `calculate_bmi_bmr_tdee`
* `calculate_macronutrient_distribution`
* `evaluate_sleep_circadian_risk`
* `evaluate_cognitive_arousal_load`

计算器是数值工具，不是诊断工具；输入、单位、输出和运行日期应在档案中可追溯。

### 4. 三维流程审计与双轨交付

审计不提供固定医学结论，而是要求 Agent 逐项核对：

* 药理与器官毒性：药物清单、剂量、相互作用、特殊人群和红旗；
* 营养与生化相互作用：饮食、补剂、服用时间和需要检索的相互作用；
* 代谢与系统应激：睡眠、活动、压力、症状时间线和环境变化。

交付时同时生成患者/家属版行动计划和医生 SBAR 沟通摘要，并把带来源的结论写回本地。

### 5. 交付前自审闸门

[`resources/protocols/self_review.md`](resources/protocols/self_review.md) 要求在交付前检查：

* 每条关键结论是否有来源、日期和可打开链接；
* 所有数字是否可追溯到原始资料或 `clinical_calculator.py`，并抽查复算；
* 证据、成员档案和会话前文是否一致；
* 是否主动记录一个替代解释和它对置信度的影响；
* 是否标注不确定性并漏检急重症红旗。

任何一项不通过，都必须回到对应阶段修正，不能直接输出。

## 📂 项目结构

```text
family-doctor-agent-skill/
├── README.md
├── README_EN.md
├── AGENTS.md
├── SKILL.md
├── CONTRIBUTING.md
├── LICENSE
├── scripts/
│   └── clinical_calculator.py
├── tests/
│   └── test_clinical_calculator.py
└── resources/
    ├── protocols/
    │   ├── evidence_sourcing.md       # 如何检索、引用和处理不确定性
    │   └── self_review.md             # 交付前自审与红队复核
    ├── templates/
    │   ├── member_index.md            # 开窗即读的成员入口清单
    │   ├── family_member_profile.md   # 成员身份与长期基线
    │   ├── health_timeline_log.md     # 带时间戳的检查与事件时间轴
    │   ├── active_interventions.md    # 用药/补剂/饮食/训练与审计
    │   ├── soap_consultation_template.md
    │   └── sbar_doctor_ticket.md
    └── examples/
        └── father_case_study.md       # 方法落地示例
```

## 🚀 快速开始

```bash
git clone https://github.com/ZeKaiNie/family-doctor-agent-skill.git ~/.gemini/config/skills/family-doctor-agent-skill
cd ~/.gemini/config/skills/family-doctor-agent-skill
python scripts/clinical_calculator.py
python -m pytest -q
```

在自己的档案工作区为每位成员建立目录，并首先复制：

1. `resources/templates/member_index.md`
2. `resources/templates/family_member_profile.md`
3. `resources/templates/active_interventions.md`
4. `resources/templates/health_timeline_log.md`

新会话先读 Index，再按问题展开其它文件。涉及医学结论时遵循证据检索协议并实时查证。

## 🔌 兼容安装

本项目采用 Agent Skills 的通用 `SKILL.md` 格式，并保留一个根目录 `AGENTS.md` 作为跨 Agent 通用入口。不要为不同 Agent 复制多份正文：优先让各工具直接发现仓库中的 `SKILL.md`，或使用符号链接/路径引用指向同一文件。

### Claude Code

项目级安装（推荐团队共享）：

```bash
mkdir -p .claude/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .claude/skills/family-doctor-agent-skill/SKILL.md
```

也可以将仓库目录放入个人技能目录 `~/.claude/skills/family-doctor-agent-skill/`。在 Claude Code 中用 `/skills` 检查发现结果；项目级 `AGENTS.md` 仍作为仓库工作规则。

### Gemini CLI / Antigravity

Gemini CLI 支持项目级 `.gemini/skills/`、用户级 `~/.gemini/skills/`，以及兼容别名 `.agents/skills/`。Antigravity 常用用户级 `~/.gemini/antigravity/skills/`。从仓库根执行：

```bash
mkdir -p .gemini/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .gemini/skills/family-doctor-agent-skill/SKILL.md
```

Gemini CLI 中用 `/skills list` 验证；Antigravity 若使用专用目录，可把同一仓库目录链接到 `~/.gemini/antigravity/skills/family-doctor-agent-skill`。需要时先在 Gemini CLI 中启用/信任 Skills 功能。

### Cursor

Cursor 的项目规则入口是 `.cursor/rules/`。不复制正文时，直接在 Cursor 中打开仓库并将 `SKILL.md` 作为项目上下文；如果团队已启用基于文件的规则，可在 `.cursor/rules/` 建立指向根 `SKILL.md` 的符号链接（或使用团队现有的规则引用机制），确保单一事实源仍是 `SKILL.md`。根目录 `AGENTS.md` 同时保留给其它兼容 Agent。

### Codex 与其它 AGENTS.md 兼容 Agent

Codex 的项目级 Skills 目录是 `.agents/skills/`，用户级目录是 `~/.agents/skills/`：

```bash
mkdir -p .agents/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .agents/skills/family-doctor-agent-skill/SKILL.md
```

其它遵循 `AGENTS.md` 开放格式的 Agent，直接从仓库根读取 `AGENTS.md`；该文件再指向 `SKILL.md`、证据协议和自审协议。这样无需为每个 Agent 维护一份正文。

### 自定义 Agent 框架

将根目录 `SKILL.md` 作为 system prompt 或可按需加载的工作流文件，把 `resources/protocols/`、`resources/templates/` 和 `scripts/` 保留为同一仓库中的文件库。启动时先读取成员档案目录的 `member_index.md`，不要把医学事实预先塞入 system prompt。

## 🧪 方法落地示例

[`resources/examples/father_case_study.md`](resources/examples/father_case_study.md) 展示如何用统一文件名、时间戳、干预审计和随访模板组织一个家庭成员档案；档案入口应为 `member_index.md`。

## ⚖️ 免责声明

本项目用于研究、健康管理辅助和与医生沟通的结构化记录，不构成医疗诊断、处方或最终决策。出现急重症红旗时请立即联系急救或前往正规医疗机构；所有药物和治疗调整遵循执业医生意见。

## 🤝 贡献

欢迎改进协议、模板、计算器和测试。请不要把具体医学事实、固定剂量表或会过时的指南摘要提交到仓库；需要表达医学结论时，改进“如何检索、引用和记录”的方法。

本项目采用 [MIT License](LICENSE)。
