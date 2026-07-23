<h1 align="center">
  🩺 Family Doctor Agent Skill 3.0
</h1>

<p align="center">
  <b>Universal Health & Life Meta-Architecture Agent Skill for AI Assistants</b>
</p>

<p align="center">
  <a href="https://github.com/topics/ai-agent"><img src="https://img.shields.io/badge/AI--Agent-Skill%203.0-blueviolet?style=for-the-badge&logo=openai" alt="AI Agent Skill"></a>
  <a href="https://python.org"><img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Language-%E4%B8%AD%E6%96%87-blue?style=for-the-badge" alt="Chinese README"></a>
  <img src="https://img.shields.io/badge/Evidence--Based-KDIGO%20%7C%20ADA%20%7C%20ESC-success?style=for-the-badge" alt="Evidence Based">
</p>

<p align="center">
  <a href="#-key-highlights">Highlights</a> •
  <a href="#-system-architecture">Architecture</a> •
  <a href="#-5-universal-health-domains">5 Health Domains</a> •
  <a href="#-3d-conflict-audit-matrix">3D Audit Matrix</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-disclaimer">Disclaimer</a>
</p>

---

## 💡 Why Family Doctor Agent Skill 3.0?

Traditional medical AI agents are often limited to single-turn Q&A or hardcoded disease checklists. They lack **longitudinal health tracking, deep biochemical reasoning, and multi-domain adaptability**.

**Family Doctor Agent Skill 3.0** is an open-source AI Agent Skill based on a **Universal Meta-Architecture Engine**. It uncouples disease boundaries, natively adapting to:
* 🏥 **Clinical Rehabilitation** (Chronic Kidney Disease, Hypertension, Diabetes, Hair Loss, Acne, Orthodontics).
* 🌿 **Biohacking & Longevity** (Supplements, Anti-inflammatory diet, Phytate/Oxalate anti-nutrients, Micronutrient absorption).
* 🧠 **Cognitive & Mental Optimization** (Brain Fog resolution, Circadian rhythm, Cortisol/Melatonin, Study stress).
* 🏋️ **Fitness & Biomechanics** (BMR/TDEE, Protein meal distribution, Joint safety, Hypertrophy).
* 👶 **Life-Stage Adaptation** (Pediatric growth, Adolescent exams, Geriatric sarcopenia & fall prevention).

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    A[User Query / Lab Reports / Photos] --> B[Layer 1: Patient ID & Timestamped EMR Ingestion]
    B --> C[Layer 2: Dynamic Intent Dispatcher]
    
    C --> D1[Domain A: Clinical & Disease]
    C --> D2[Domain B: Biohacking & Longevity]
    C --> D3[Domain C: Cognition & Mind]
    C --> D4[Domain D: Fitness & Biomechanics]
    C --> D5[Domain E: Life-Stage Adaptation]
    
    D1 & D2 & D3 & D4 & D5 --> E[Layer 3: 3D Audit Matrix + Python Calculator]
    
    E --> F1[1D: Pharmacological & Organ Safety]
    E --> F2[2D: Biochemical & Nutrient Interference]
    E --> F3[3D: Metabolic & Circadian Stress]
    
    F1 & F2 & F3 --> G[Layer 4: Double-Track Output Protocol]
    
    G --> H1[Patient / Family 24H Action Plan]
    G --> H2[SBAR Doctor Communication Card]
    G --> I[SOAP Timestamped Logs]
```

---

## 🔥 Key Features

1. **Decoupled 5 Universal Domains**: Dynamically dispatches knowledge for clinical, nutritional, mental, fitness, or pediatric/geriatric intent.
2. **3D Audit Engine**:
   - **1D Organ Safety**: eGFR checks, nephro/hepatotoxicity, Red-Flag emergency triage.
   - **2D Biochemical & Anti-Nutrient**: Phytate/Oxalate chelating Zinc/Iron/Calcium; High-protein colon fermentation producing $H_2S$; Artificial sweeteners disrupting gut microbiome.
   - **3D Metabolic & Circadian**: FODMAPs endotoxemia ($LPS$) causing brain fog; Late bedtime suppressing Cortisol Awakening Response ($CAR$).
3. **Python Clinical Calculator (`clinical_calculator.py`)**: Zero-hallucination calculations for eGFR (CKD-EPI 2021), BMI/TDEE, Protein/kg targets, and Sleep/Brain fog risk indices.
4. **SBAR & SOAP Double-Track Protocol**: Outputs plain-language patient action plans and structured doctor tickets.

---

## 🚀 Quick Start

```bash
git clone https://github.com/YOUR_USERNAME/family-doctor-agent-skill.git ~/.gemini/config/skills/family-doctor-agent-skill
```

---

## ⚖️ Disclaimer

This project is for research, educational, and personal health tracking purposes only. It does NOT constitute medical diagnosis or treatment. Consult a licensed physician for medical decisions.

---

## 🤝 License

[MIT License](LICENSE) © 2026.
