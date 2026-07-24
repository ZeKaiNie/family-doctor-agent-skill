<div align="center">

# 🩺 Family Doctor Agent Skill

### 让 Agent 现查现证、持久化档案、换窗口秒接手的健康管理方法层

<p>
  <a href="https://github.com/ZeKaiNie/family-doctor-agent-skill/actions"><img src="https://img.shields.io/badge/Agent%20Skills-compatible-6f42c1?style=flat" alt="Agent Skills compatible"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2ea44f?style=flat" alt="MIT License"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.9%2B-3776ab?style=flat&logo=python&logoColor=white" alt="Python 3.9+"></a>
  <a href="https://github.com/ZeKaiNie/family-doctor-agent-skill/pulls"><img src="https://img.shields.io/badge/PRs-welcome-8957e5?style=flat" alt="PRs welcome"></a>
  <a href="README_EN.md"><img src="https://img.shields.io/badge/English-README-f1e05a?style=flat" alt="English README"></a>
</p>

<p>
  <a href="#-为什么是方法层">为什么是方法层</a> •
  <a href="#-五阶段工作管线">工作管线</a> •
  <a href="#-核心能力">核心能力</a> •
  <a href="#-快速开始">快速开始</a> •
  <a href="#-兼容安装">兼容安装</a> •
  <a href="#-roadmap">Roadmap</a> •
  <a href="#-faq">FAQ</a>
</p>

<sub>方法层，不是医学知识库 · 现查现证 · 本地持久化 · 开窗即读 · 交付前自审</sub>

</div>

---

## 💡 为什么是方法层？

Family Doctor Agent Skill **不是医学知识库**，而是一套约束 Agent 工作方式的协议层。它只解决三个长期痛点：

| 传统医疗 AI | 本项目 |
| :--- | :--- |
| 知识写死在提示词或文件里，容易过时 | **现查现证**：涉及剂量、安全、相互作用、指南和时效性结论时，实时检索并引用来源 |
| 依赖聊天记忆，换窗口就丢上下文 | **本地持久档案**：用 Markdown Schema 保存成员身份、时间轴、现用干预、SOAP 和 SBAR |
| 每次新会话都要重新讲一遍病史 | **开窗即读**：先读 `member_index.md`，按清单秒重建病人全貌 |
| 模型口算体检、剂量和代谢数字 | **Python 计算器**：所有数值可追溯到输入、单位和函数输出 |
| 直接给出看似完整的答案 | **交付前自审**：来源、数值、一致性、红队视角、不确定性和红旗逐项复核 |

医学知识会更新，模型也可能犯错；本仓库因此不保存固定医学事实，只提供协议、数据结构、计算器和测试。

## 🏛️ 五阶段工作管线

```mermaid
flowchart TD
    A[新会话 / 用户问题 / 报告或照片] --> S0[Stage 0: 读取 member_index.md<br/>挂载本地档案全貌]
    S0 --> S1[Stage 1: 意图分类与研究计划<br/>不挂载医学知识库]
    S1 --> S2[Stage 2: 实时取证<br/>权威来源 + 日期 + 链接]
    S2 --> S3[Stage 3: 三维流程审计<br/>问题清单 + 计算器]
    S3 --> S35[Stage 3.5: 交付前自审<br/>来源 / 数值 / 一致性 / 红队 / 红旗]
    S35 --> S4[Stage 4: 患者版 + SBAR<br/>带时间戳写回并更新 Index]
    S4 --> A
```

五类意图（临床、身体保健与营养、认知与学习、健身训练、全生命周期）只用于规划“要研究什么”，不是知识库目录，也不代表固定疾病清单。

## 🔥 核心能力

- 🔎 **现查现证**<br>
  [`evidence_sourcing.md`](resources/protocols/evidence_sourcing.md) 规定何时必须联网、来源优先级、引用格式，以及证据不足或冲突时如何表达不确定性。

- 🗂️ **本地持久化**<br>
  用 [`member_index.md`](resources/templates/member_index.md) 作为成员档案入口，串起成员档案卡、健康时间轴、现用干预、SOAP 和 SBAR。

- ⚡ **开窗即读**<br>
  新 Agent / 新窗口先读取 Index，再按需展开最新档案；病人不必重复输入已经保存的信息。

- 🧮 **严谨数值计算**<br>
  `clinical_calculator.py` 覆盖 eGFR、BMI/BMR/TDEE、蛋白质分配、睡眠节律和认知唤醒风险；输入、单位、输出和运行日期应可追溯。

- 🧭 **三维流程审计**<br>
  按药理与器官毒性、营养与生化相互作用、代谢与系统应激逐项列问题、查证据、记录不确定性。

- 🛡️ **交付前自审**<br>
  [`self_review.md`](resources/protocols/self_review.md) 强制核对关键来源、数字复算、档案一致性、替代解释、不确定性和急重症红旗。

- 🧾 **双轨交付**<br>
  同时生成通俗的患者/家属行动计划和结构化 SBAR 医生沟通摘要，并带时间戳写回本地档案。

## 📁 档案读取顺序

```text
member_index.md
  → family_member_profile.md + active_interventions.md
  → 按问题展开 health_timeline_log.md / SOAP / SBAR
  → 研究、计算、输出
  → 写回档案并更新 member_index.md
```

## 🚀 快速开始

```bash
git clone https://github.com/ZeKaiNie/family-doctor-agent-skill.git
cd family-doctor-agent-skill
python scripts/clinical_calculator.py
python -m pytest -q
```

为每位成员建立独立档案目录，首先复制：

```text
resources/templates/member_index.md
resources/templates/family_member_profile.md
resources/templates/active_interventions.md
resources/templates/health_timeline_log.md
```

随后让新会话先读 Index，再按问题展开其它文件。涉及医学结论时遵循证据检索协议并实时查证。

## 🔌 兼容安装

本项目采用通用 `SKILL.md` 格式，并保留根目录 `AGENTS.md` 作为跨 Agent 入口。不同 Agent 不复制多份正文：优先发现同一个 `SKILL.md`，或用符号链接/路径引用指向它。

<details>
<summary><b>Claude Code</b></summary>

项目级安装（推荐团队共享）：

```bash
mkdir -p .claude/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .claude/skills/family-doctor-agent-skill/SKILL.md
```

个人级目录：`~/.claude/skills/family-doctor-agent-skill/`。用 `/skills` 检查发现结果。

</details>

<details>
<summary><b>Gemini CLI / Antigravity</b></summary>

Gemini CLI 支持项目级 `.gemini/skills/`、用户级 `~/.gemini/skills/`，以及兼容别名 `.agents/skills/`。Antigravity 常用 `~/.gemini/antigravity/skills/`。

```bash
mkdir -p .gemini/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .gemini/skills/family-doctor-agent-skill/SKILL.md
```

Gemini CLI 中用 `/skills list` 验证；按需启用或信任 Skills 功能。

</details>

<details>
<summary><b>Cursor</b></summary>

Cursor 的项目规则入口是 `.cursor/rules/`。为避免第二份正文，直接将 `SKILL.md` 作为项目上下文；若团队使用文件规则，可在 `.cursor/rules/` 建立指向根 `SKILL.md` 的符号链接。根目录 `AGENTS.md` 继续作为通用项目规则。

</details>

<details>
<summary><b>Codex 与其它 AGENTS.md 兼容 Agent</b></summary>

Codex 项目级 Skills 目录是 `.agents/skills/`，用户级目录是 `~/.agents/skills/`：

```bash
mkdir -p .agents/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .agents/skills/family-doctor-agent-skill/SKILL.md
```

其它兼容 `AGENTS.md` 的 Agent 直接从仓库根读取 `AGENTS.md`。

</details>

<details>
<summary><b>自定义 Agent 框架</b></summary>

把根目录 `SKILL.md` 作为 system prompt 或按需加载的工作流文件，把 `resources/protocols/`、`resources/templates/` 和 `scripts/` 作为同一仓库的文件库。启动时先读成员档案目录的 `member_index.md`。

</details>

## 🗺️ Roadmap

- [ ] 扩展更多可验证的计算器函数与测试
- [ ] 增加更多 Agent 兼容入口和自动发现示例
- [ ] 丰富不含医学知识固化的示例档案库
- [ ] 提供更多语言版本的协议与模板说明

## ⭐ Star History

<div align="center">
  <a href="https://www.star-history.com/#ZeKaiNie/family-doctor-agent-skill">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=ZeKaiNie/family-doctor-agent-skill&amp;type=Date&amp;theme=dark">
      <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=ZeKaiNie/family-doctor-agent-skill&amp;type=Date">
      <img src="https://api.star-history.com/svg?repos=ZeKaiNie/family-doctor-agent-skill&amp;type=Date" alt="Star History Chart">
    </picture>
  </a>
</div>

## ❓ FAQ

<details>
<summary><b>会不会把我的隐私数据上传到仓库？</b></summary>

本项目只规定本地档案如何组织，不会自动上传任何病人数据。请由使用者自行管理本地文件、权限、备份和脱敏。

</details>

<details>
<summary><b>为什么不内置医学知识？</b></summary>

医学知识会更新且依赖具体人群、地区和时间。本项目的核心价值是规范 Agent 现查现证、引用来源、记录个体状态和复核输出，而不是维护容易过时的事实表。

</details>

<details>
<summary><b>能替代医生吗？</b></summary>

不能。本项目用于研究、健康管理辅助和与医生沟通的结构化记录，不构成诊断、处方或最终医疗决策。急症和治疗调整应遵循正规医疗流程。

</details>

<details>
<summary><b>五类意图是不是五套医学知识库？</b></summary>

不是。它们只是帮助 Agent 规划研究范围的分类维度；具体医学结论必须针对当前问题实时取证。

</details>

## 🧪 方法落地示例

[`resources/examples/father_case_study.md`](resources/examples/father_case_study.md) 展示如何用统一文件名、时间戳、干预审计和随访模板组织家庭成员档案；档案入口应为 `member_index.md`。

## ⚖️ 免责声明

本项目用于研究、健康管理辅助和与医生沟通的结构化记录，不构成医疗诊断、处方或最终决策。出现急重症红旗时请立即联系急救或前往正规医疗机构；所有药物和治疗调整遵循执业医生意见。

## 🤝 贡献与许可

欢迎改进协议、模板、计算器和测试。请不要把具体医学事实、固定剂量表或会过时的指南摘要提交到仓库；需要表达医学结论时，改进“如何检索、引用和记录”的方法。

本项目采用 [MIT License](LICENSE)。

<div align="center">
  <sub>Built for durable context, cautious evidence, and better handoffs.</sub>
</div>
