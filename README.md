<h1 align="center">
  🩺 Family Doctor Agent Skill 3.0
</h1>

<p align="center">
  <b>通用全家健康与生命系统 Agent Skill｜全场景 AI 私人医生与生命优化元架构</b>
</p>

<p align="center">
  <a href="https://github.com/topics/ai-agent"><img src="https://img.shields.io/badge/AI--Agent-Skill%203.0-blueviolet?style=for-the-badge&logo=openai" alt="AI Agent Skill"></a>
  <a href="https://python.org"><img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"></a>
  <a href="README_EN.md"><img src="https://img.shields.io/badge/Language-English-orange?style=for-the-badge" alt="English README"></a>
  <img src="https://img.shields.io/badge/Evidence--Based-KDIGO%20%7C%20ADA%20%7C%20ESC-success?style=for-the-badge" alt="Evidence Based">
</p>

<p align="center">
  <a href="#-项目亮点">项目亮点</a> •
  <a href="#-架构图解">架构图解</a> •
  <a href="#-五大通用健康域">五大健康域</a> •
  <a href="#-三维冲突审计">三维审计</a> •
  <a href="#-快速开始">快速开始</a> •
  <a href="#-实战案例">实战案例</a> •
  <a href="#-免责声明">免责声明</a>
</p>

---

## 💡 为什么选择 Family Doctor Skill 3.0？

传统的医疗 AI 往往局限于“回答单次问答”或“硬编码几种疾病”，缺乏**长期的健康追踪、全局的生化机制剖析以及跨领域的自适应能力**。

**Family Doctor Agent Skill 3.0** 是一套基于 **通用元架构与方法论引擎（Meta-Architecture Engine）** 的开源 AI 技能标准。它彻底解耦了疾病种类的限制，天然自适应并涵盖全家人的：
* 🏥 **临床疾病康复**（肾脏慢病、高血压、糖尿病、皮肤科脱发/痤疮、口腔正畸等）
* 🌿 **身体保健与抗衰**（补剂防线、抗炎饮食、植酸/草酸抗营养因子、微量元素吸收）
* 🧠 **脑力与学习状态调控**（脑雾 Brain Fog 消除、昼夜节律、皮质醇/褪黑素、考前应激）
* 🏋️ **健身体态与生物力学**（BMR/TDEE、蛋白质平摊计算、关节保护、肌肉合成）
* 👶 **全生命周期适应**（儿童成长、青少年高压、老年肌少症/跌倒预防）

---

## 🏛️ 架构图解 (System Architecture)

系统采用经典的**四层元架构管线**与**双轨交付机制**：

```mermaid
flowchart TD
    A[用户输入 / 报告单 / 物理照片 / 咨询问题] --> B[Layer 1: 成员身份识别与时间戳 EMR 挂载]
    B --> C[Layer 2: 动态意图分发器 Domain Dispatcher]
    
    C --> D1[Domain A: 临床与疾病康复]
    C --> D2[Domain B: 身体保健与抗衰]
    C --> D3[Domain C: 认知与学习状态]
    C --> D4[Domain D: 健身训练与体态]
    C --> D5[Domain E: 全生命周期适应]
    
    D1 & D2 & D3 & D4 & D5 --> E[Layer 3: 三维通用冲突审计矩阵 + Python 计算器]
    
    E --> F1[1D: 药理与器官毒性维<br/>eGFR/肝肾/急重症红牌]
    E --> F2[2D: 生化与营养拮抗维<br/>植酸螯合/大肠腐败/代糖]
    E --> F3[3D: 代射与系统应激维<br/>内毒素/昼夜节律/皮质醇]
    
    F1 & F2 & F3 --> G[Layer 4: 双轨方案交付 Protocol Output]
    
    G --> H1[【患者/家属版】<br/>24H精准作息+饮食+护理守则]
    G --> H2[【医生呈递单】<br/>SBAR 结构化专家沟通卡]
    G --> I[本地时间戳日志固化 SOAP Log]
```

---

## 🔥 核心功能特色 (Key Features)

### 1. ⚙️ 通用元架构与五大健康域自适应
拒绝硬编码！无论是“肾病多药联合”、“雄脱与皮肤针清护理”、“考前脑雾与学习昏沉”，还是“深蹲膝痛与蛋白质分配”，Agent 均能自动识别意图并挂载对应领域知识库。

### 2. 🚨 三维立体通用冲突与拮抗审计矩阵 (3D Audit Engine)
* **1D 药理与毒性维**：处方药冲突、肝肾毒性 (eGFR/肌酐)、**急重症红牌预警**（胸痛/呼吸困难等强制引导 120）。
* **2D 生化与营养拮抗维**：
  * **植酸/草酸**强力螯合二价阳离子（锌/铁/钙）致暗黄/脱发。
  * 单餐蛋白质负荷 > 40g 导致大肠发酵腐败产生**硫化氢 (H2S)** 与臭屁。
  * 代糖（三氯蔗糖）破坏肠道双歧杆菌。
* **3D 代射与系统应激维**：高 FODMAPs 食物引发轻度**内毒素血症 (LPS)** 与**脑雾**；熬夜与醒后卧床看手机抑制**皮质醇唤醒反应 (CAR)**。

### 3. 🐍 内置 Python 临床与运动计算器 (`clinical_calculator.py`)
避免大模型数值幻觉！内置可直接运行的工具包：
```bash
python scripts/clinical_calculator.py
```
* `calculate_egfr`：CKD-EPI 2021 肾功能精准分期
* `calculate_bmi_bmr_tdee`：代谢与健身热量基线
* `calculate_macronutrient_distribution`：蛋白质平摊与大肠发酵预警
* `evaluate_sleep_circadian_risk`：昼夜节律与脑雾风险指数

### 4. 📄 SBAR 医患双轨输出与 SOAP 格式化归档
* **患者/家属版**：无医学门槛的 24H 康复计划、膳食替换公式、护理守则。
* **医生呈递单 (SBAR Ticket)**：Situation, Background, Assessment, Recommendation 结构化卡片，面诊时直接呈递给医院专科医生。

---

## 📂 项目文件目录树 (Project Structure)

```text
family-doctor-agent-skill/
├── README.md                            # 项目主页（中文）
├── README_EN.md                         # 项目主页（英文）
├── AGENTS.md                            # 给 AI Coding Agent 的读取指令规范
├── SKILL.md                             # 3.0 通用元架构主控制中心定义
├── LICENSE                              # MIT 开源许可协议
├── CONTRIBUTING.md                      # 社区贡献指南
├── .gitignore                           # Git 忽略配置
├── scripts/
│   └── clinical_calculator.py           # 通用临床、营养、健身与节律 Python 计算器
└── resources/
    ├── templates/                       # 标准 Schema 模板库
    │   ├── family_member_profile.md     # 成员档案卡 (含 5 大域基线)
    │   ├── health_timeline_log.md       # 带时间戳全量数据/照片转码 Schema
    │   ├── active_interventions.md      # 用药/补剂/饮食/训练/作息 三维审计表
    │   ├── soap_consultation_template.md# 标准化 SOAP 诊断随访日志模板
    │   └── sbar_doctor_ticket.md        # 专科医生 SBAR 沟通单模板
    ├── references/                      # 模块化参考知识库
    │   ├── clinical_guidelines.md       # 临床疾病与用药安全 (KDIGO/AGA脱发/痤疮/正畸)
    │   ├── functional_nutrition.md      # 功能营养学、肠脑轴、FODMAPs 与植酸手册
    │   └── fitness_and_cognition.md     # 运动生物力学、蛋白质分配、昼夜节律与脑雾手册
    └── examples/                        # 真实案例标杆示范
        └── father_case_study.md         # 肾脏慢病与痛风住院全流程示例
```

---

## 🚀 快速开始 (Quick Start)

### 1. 安装与配置 Skill

#### 在 Google Antigravity / Claude Code 中安装：
将本项目克隆或复制到您的全局 Skill 技能目录下：
```bash
git clone https://github.com/YOUR_USERNAME/family-doctor-agent-skill.git ~/.gemini/config/skills/family-doctor-agent-skill
```

#### 在自定义 LLM / Custom Agent 框架中使用：
把 `SKILL.md` 的内容作为 System Prompt 的一部分挂载，并将 `resources/` 目录作为 RAG 知识库索引即可。

### 2. 建立首位家庭成员档案

在您的工作区创建文件夹：`家庭健康档案库/张三/`，并套用 `resources/templates/` 下的 Schema 创建：
1. `member_profile.md`
2. `active_interventions.md`
3. `health_timeline_log.md`

### 3. 发起对话与分析

在聊天框中直接向 AI 发起问诊或上传化验单/照片：
> **示例指令**：“/family-doctor-agent-skill 我最近总觉得脑袋昏沉发懵，晚上1点睡，每天吃大量豆浆杂豆和140g蛋白质，帮我排查一下原因并调整方案。”

---

## 🧪 真实案例展示 (Case Studies)

<details>
<summary><b>案例 1：慢性肾脏病 (CKD 3期) 与高尿酸 GDMT 调药审计</b></summary>

* **背景**：患者肌酐 160 µmol/L，尿酸 680 µmol/L，使用缬沙坦氢氯噻嗪致尿酸飙升，且尿 pH 5.0。
* **审计结果**：氢氯噻嗪竞争性抑制尿酸排泄（禁用）；促排药苯溴马隆在酸性尿下极易致尿酸结晶梗阻（禁忌）。
* **优化方案**：换用非布司他 + 碳酸氢钠碱化尿液 + 纯 ARB / SGLT2i 保护肾功能。
</details>

<details>
<summary><b>案例 2：高蛋白发酵、大肠腐败与“肠-脑轴”脑雾</b></summary>

* **背景**：65kg 体重每日集中摄入 140g 蛋白质及海量杂豆，出现严重臭屁、体胀、面部暗黄与脑袋昏沉。
* **生化机制**：单餐蛋白负荷超标导致大肠腐败产生 H2S；杂豆高 FODMAPs 发酵致轻度内毒素血症 (LPS) 入血激活脑部小胶质细胞，引发脑雾。
* **优化方案**：蛋白质平摊至 4 餐，杂豆换为藜麦/燕麦/白米，补甘氨酸锌应对植酸拮抗。
</details>

---

## ⚖️ 临床免责声明 (Medical Disclaimer)

> [!CAUTION]
> **医疗免责声明**：本开源项目 (Family Doctor Agent Skill) 仅用于学术研究、健康管理辅助及科普参考，**不构成任何形式的临床诊断、处方开具或最终医疗决策**。遇到突发急重症（如胸痛、剧烈腹痛、呼吸困难等），请立刻拨打 120 或前往正规医院急诊就诊。所有涉及药物及治疗方案的调整，务必在执业医师面诊指导下进行。

---

## 🤝 贡献与开源许可 (Contributing & License)

欢迎提交 Issue 和 Pull Request！无论是补充新的临床专科参考手册、优化 Python 计算器，还是改进 Markdown 模板，我们都无比欢迎。

本项目采用 [MIT License](LICENSE) 开源协议。
