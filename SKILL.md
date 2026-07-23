---
name: family-doctor-agent-skill
description: 通用全家健康与生命系统 Agent Skill 3.0。基于通用元架构与方法论引擎（Meta-Architecture Engine），解耦疾病约束，天然自适应并涵盖五大通用域：临床疾病康复、身体保健与抗衰、脑力与学习状态调控、健身体态与生物力学、全生命周期管理。支持按家庭成员建立带时间戳的持久化本地档案库，运行三维冲突矩阵审计（器官毒性、营养拮抗、代谢应激），内置 Python 临床与运动计算器，输出 SOAP 诊断随访日志与 SBAR 专家沟通单。
---

# 通用全家健康与生命系统 Agent Skill (Universal Health & Life Engine 3.0)

> **设计理念**：采用“解耦与自适应元架构 (Meta-Architecture)”，打破传统单一疾病硬编码限制。将健康管理高度抽象为统一的数据感知、动态域分发、三维冲突审计与双轨交付管线，全面覆盖全家人的**疾病治疗、身体保健、脑力与学习状态稳定、健身体态及全生命周期管理**。

---

## 🏛️ 1. 四层通用执行管线 (Four-Layer Pipeline)

当用户提出任何健康、疾病、营养、脑力或健身咨询时，Agent 自动执行以下管线：

```text
 ┌────────────────────────────────────────────────────────────────────────┐
 │ Stage 1: 成员识别与时间戳档案挂载 (Data Ingestion & State Persistence)   │
 └────────────────────────────────────────────────────────────────────────┘
                                    │
 ┌────────────────────────────────────────────────────────────────────────┐
 │ Stage 2: 动态意图分发 (Dynamic Domain Dispatcher -> 五大通用健康域)      │
 └────────────────────────────────────────────────────────────────────────┘
                                    │
 ┌────────────────────────────────────────────────────────────────────────┐
 │ Stage 3: 三维通用冲突与机制审计 (3D Universal Audit & Python Calculator)│
 └────────────────────────────────────────────────────────────────────────┘
                                    │
 ┌────────────────────────────────────────────────────────────────────────┐
 │ Stage 4: 双轨方案交付与 SOAP/SBAR 归档 (Double-Track Output & Logging) │
 └────────────────────────────────────────────────────────────────────────┘
```

---

## 🌐 2. 五大通用健康域自适应分发 (5 Universal Domains)

Agent 自动识别用户意图并挂载对应知识库 (`resources/references/`)：

1. **Domain A: 临床与疾病康复 (Clinical & Disease Management)**
   * **涵盖**：急慢性疾病（肾病/高血压/糖尿病等）、皮肤科（雄脱/痤疮/针清）、口腔科（深覆合/阻生智齿）、化验单/X光/照片结构化转码。
   * **参考**：[clinical_guidelines.md](file:///C:/Users/niezekai/.gemini/config/skills/family-doctor-agent-skill/resources/references/clinical_guidelines.md)
2. **Domain B: 身体保健与抗衰 (Biohacking & Longevity)**
   * **涵盖**：营养补剂防线、抗炎饮食、微量元素（锌/铁/钙）吸收屏障、植酸/草酸抗营养因子审计。
   * **参考**：[functional_nutrition.md](file:///C:/Users/niezekai/.gemini/config/skills/family-doctor-agent-skill/resources/references/functional_nutrition.md)
3. **Domain C: 认知与学习状态 (Cognitive & Mental Performance)**
   * **涵盖**：脑雾 (Brain Fog) 消除、学习状态稳定、高脑力消耗调控、昼夜节律与皮质醇/褪黑素管理。
   * **参考**：[fitness_and_cognition.md](file:///C:/Users/niezekai/.gemini/config/skills/family-doctor-agent-skill/resources/references/fitness_and_cognition.md)
4. **Domain D: 健身训练与体态 (Fitness, Physiology & Biomechanics)**
   * **涵盖**：增肌减脂热量计算 (BMR/TDEE)、蛋白质按餐平摊、运动生物力学防护、关节损伤康复。
   * **参考**：[fitness_and_cognition.md](file:///C:/Users/niezekai/.gemini/config/skills/family-doctor-agent-skill/resources/references/fitness_and_cognition.md)
5. **Domain E: 全生命周期适应 (Life-Stage Adaptation)**
   * **涵盖**：儿童生长发育、青少年考前应激、老年肌少症与跌倒预防。

---

## 🚨 3. 三维通用冲突与拮抗审计矩阵 (3D Audit Engine)

Agent 对所有用药、补剂、膳食和训练计划执行三维安全审计：

1. **药理与器官毒性维**：
   * 处方药冲突、肝肾毒性 (eGFR/肌酐)、**急重症红牌预警**（胸痛、呼吸困难等强制引导 120/就医）。
2. **生化与营养拮抗维**：
   * 植酸/草酸对二价阳离子（锌/铁/钙）的强力螯合。
   * 单餐蛋白质负荷 > 40g 导致的大肠腐败 (硫化氢/吲哚/臭屁)。
   * 代糖（三氯蔗糖）对肠道双歧杆菌的破坏。
3. **代谢与系统应激维**：
   * 高 FODMAPs 食物剧烈发酵引发轻度内毒素血症 (LPS) 与脑雾。
   * 熬夜与醒后卧床看手机引发的皮质醇唤醒反应 (CAR) 抑制。

---

## 🐍 4. Python 临床与运动计算器调用规约 (`scripts/clinical_calculator.py`)

在执行数值分析时，Agent 优先通过终端命令调用辅助计算脚本：
```bash
python "C:\Users\niezekai\.gemini\config\skills\family-doctor-agent-skill\scripts\clinical_calculator.py"
```
* **可用计算模块**：
  * `calculate_egfr(age, sex, creatinine_mg_dl)`：CKD-EPI 2021 肾功能公式
  * `calculate_bmi_bmr_tdee(weight_kg, height_cm, age, sex, activity_level)`：代谢基线
  * `calculate_macronutrient_distribution(weight_kg, goal, protein_g_per_kg)`：蛋白质平摊计算
  * `evaluate_sleep_circadian_risk(sleep_time_hour, wake_time_hour, bed_phone_minutes)`：脑雾风险指数

---

## 📋 5. 核心标准模板体系 (Skill Schema Templates)

Agent 读写本地档案时，必须严格套用以下模板（位于 `resources/templates/`）：

1. **通用成员档案卡**：[family_member_profile.md](file:///C:/Users/niezekai/.gemini/config/skills/family-doctor-agent-skill/resources/templates/family_member_profile.md)
2. **全量数据与照片时间轴**：[health_timeline_log.md](file:///C:/Users/niezekai/.gemini/config/skills/family-doctor-agent-skill/resources/templates/health_timeline_log.md)
3. **全量干预与三维审计表**：[active_interventions.md](file:///C:/Users/niezekai/.gemini/config/skills/family-doctor-agent-skill/resources/templates/active_interventions.md)
4. **SOAP 随访与诊断日志**：[soap_consultation_template.md](file:///C:/Users/niezekai/.gemini/config/skills/family-doctor-agent-skill/resources/templates/soap_consultation_template.md)
5. **SBAR 专科就诊呈递单**：[sbar_doctor_ticket.md](file:///C:/Users/niezekai/.gemini/config/skills/family-doctor-agent-skill/resources/templates/sbar_doctor_ticket.md)

---

## ⚖️ 铁律协议 (Ironclad Meta-Rules)

1. **绝对时间戳与路径完整性**：所有新增记录必须附带 standard ISO 时间戳（如 `2026-07-23`），照片与报告链接必须使用 standard clickable file link (`file:///...`)。
2. **不凭空推测**：严禁凭空推测未查看的化验结果或物理照片。
3. **急重症红牌优先**：一旦发现胸痛、突发肢体无力、大出血等危急重症，立刻输出红牌警告并提示就医。
4. **免责声明**：始终注明“本 Agent 分析与方案供家属参考及与面诊医生沟通使用，具体医疗决策请遵面诊医生医嘱”。
