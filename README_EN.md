<h1 align="center">
  🩺 Family Doctor Agent Skill 3.0
</h1>

<p align="center">
  <b>A protocol layer for evidence retrieval, local health records, and instant cross-window handoff</b>
</p>

<p align="center">
  <a href="https://github.com/topics/ai-agent"><img src="https://img.shields.io/badge/AI--Agent-Protocol%20Layer-blueviolet?style=for-the-badge&logo=openai" alt="AI Agent Protocol Layer"></a>
  <a href="https://python.org"><img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Language-%E4%B8%AD%E6%96%87-blue?style=for-the-badge" alt="Chinese README"></a>
</p>

---

## 💡 What is this?

Family Doctor Agent Skill is **not a medical knowledge base**. It is a protocol layer that standardizes how an agent works:

1. **How to research**: for doses, safety, interactions, guidelines, and time-sensitive conclusions, retrieve current authoritative sources and cite the source, date, and link.
2. **How to store patient data**: use local Markdown schemas for identity, timelines, active interventions, SOAP notes, and SBAR handoffs.
3. **How to resume across windows**: begin every session by reading `member_index.md`, then expand the files it points to. The patient should not have to repeat stored information.

Medical knowledge changes and models can be wrong. This repository therefore stores protocols, data structures, a calculator, and tests—not a hardcoded collection of medical facts.

## 🏛️ Workflow

```mermaid
flowchart TD
    A[New session / question / report] --> S0[Stage 0: Read member_index.md<br/>Rebuild local record]
    S0 --> S1[Stage 1: Intent classification and research plan<br/>No knowledge-base mounting]
    S1 --> S2[Stage 2: Live evidence retrieval<br/>Authority + date + link]
    S2 --> S3[Stage 3: Three-dimensional process audit<br/>Checklist + calculator]
    S3 --> S35[Stage 3.5: Pre-delivery self-review<br/>Sources/numbers/consistency/red-team/red flags]
    S35 --> S4[Stage 4: Patient version + SBAR<br/>Timestamped write-back and index update]
    S4 --> A
```

The five intent dimensions—clinical, wellness/nutrition, cognition/learning, fitness, and life stage—help plan research only. They are not a disease list or a repository knowledge taxonomy.

## 🔥 Core capabilities

### 1. Live, cited evidence

[`resources/protocols/evidence_sourcing.md`](resources/protocols/evidence_sourcing.md) defines:

* when live retrieval is mandatory;
* source priority from guidelines and official institutions to systematic reviews and primary studies;
* citation fields for every decision-relevant conclusion;
* how to handle insufficient or conflicting evidence;
* the prohibition against turning retrieved medical facts into repository knowledge.

### 2. Persistent local records

Every member directory starts with [`member_index.md`](resources/templates/member_index.md). The index points to the profile, timeline, active interventions, SOAP, and SBAR files, while tracking update dates, unresolved questions, and follow-up dates.

Recommended session order:

```text
member_index.md
  → family_member_profile.md + active_interventions.md
  → expand timeline / SOAP / SBAR as needed
  → research, calculate, and respond
  → write back and update member_index.md
```

### 3. Rigorous numerical calculation

Use the calculator for examination data, unit conversions, medication quantities, kidney function, nutrition, metabolism, and risk indices:

```bash
python scripts/clinical_calculator.py
```

Available functions include `calculate_egfr`, `calculate_bmi_bmr_tdee`, `calculate_macronutrient_distribution`, `evaluate_sleep_circadian_risk`, and `evaluate_cognitive_arousal_load`.

### 4. Process audit and dual-track delivery

The audit is a checklist, not a fixed fact table:

* pharmacology and organ safety;
* nutrition and biochemical interactions;
* metabolic and systemic stress.

Deliver both a plain-language patient/family action plan and a structured SBAR clinician brief, then write the timestamped, cited result back to the local record.

### 5. Pre-delivery self-review gate

[`resources/protocols/self_review.md`](resources/protocols/self_review.md) requires a final check of:

* a source, date, and openable link for every decision-relevant conclusion;
* traceability of every number to source data or `clinical_calculator.py`, including a spot recalculation;
* consistency with evidence, the member record, and earlier statements in the session;
* one explicit alternative explanation and its effect on confidence;
* uncertainty labels and a fresh red-flag check.

Any failed item sends the workflow back to the relevant stage before delivery.

## 📂 Project structure

```text
family-doctor-agent-skill/
├── README.md
├── README_EN.md
├── AGENTS.md
├── SKILL.md
├── CONTRIBUTING.md
├── LICENSE
├── scripts/clinical_calculator.py
├── tests/test_clinical_calculator.py
└── resources/
    ├── protocols/
    │   ├── evidence_sourcing.md       # Retrieval, citation, uncertainty protocol
    │   └── self_review.md             # Pre-delivery self-review and red-team check
    ├── templates/
    │   ├── member_index.md            # Entry manifest for instant session startup
    │   ├── family_member_profile.md
    │   ├── health_timeline_log.md
    │   ├── active_interventions.md
    │   ├── soap_consultation_template.md
    │   └── sbar_doctor_ticket.md
    └── examples/
        └── father_case_study.md       # Protocol implementation example
```

## 🚀 Quick start

```bash
git clone https://github.com/ZeKaiNie/family-doctor-agent-skill.git ~/.gemini/config/skills/family-doctor-agent-skill
cd ~/.gemini/config/skills/family-doctor-agent-skill
python scripts/clinical_calculator.py
python -m pytest -q
```

For each person, create a local directory from `member_index.md`, `family_member_profile.md`, `active_interventions.md`, and `health_timeline_log.md`. Every new session reads the index first. Follow the evidence protocol whenever a medical conclusion is needed.

## 🔌 Compatibility installation

This project uses the interoperable `SKILL.md` format and keeps a root `AGENTS.md` for cross-agent project instructions. Do not maintain copied bodies for different harnesses: let each harness discover the repository's `SKILL.md`, or use a symlink/path reference to that one source.

### Claude Code

For a shared project installation:

```bash
mkdir -p .claude/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .claude/skills/family-doctor-agent-skill/SKILL.md
```

For a user-wide installation, place the repository directory at `~/.claude/skills/family-doctor-agent-skill/`. Use `/skills` to verify discovery. The root `AGENTS.md` remains the project instruction entry point.

### Gemini CLI / Antigravity

Gemini CLI discovers project skills in `.gemini/skills/` and user skills in `~/.gemini/skills/`, with `.agents/skills/` as an interoperable alias. Antigravity commonly uses `~/.gemini/antigravity/skills/`. From the repository root:

```bash
mkdir -p .gemini/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .gemini/skills/family-doctor-agent-skill/SKILL.md
```

Verify with `/skills list` in Gemini CLI. If using Antigravity's dedicated directory, link the same repository directory to `~/.gemini/antigravity/skills/family-doctor-agent-skill`; enable or trust Skills if the harness requires it.

### Cursor

Cursor's project rule entry point is `.cursor/rules/`. To avoid a second body, open the repository and add `SKILL.md` as project context. If your team uses file-based rules, create a symlink in `.cursor/rules/` pointing to the root `SKILL.md` (or use the team's file-reference mechanism), keeping `SKILL.md` as the single source. The root `AGENTS.md` remains available to other compatible agents.

### Codex and other AGENTS.md-compatible agents

Codex project skills live in `.agents/skills/`, while user skills live in `~/.agents/skills/`:

```bash
mkdir -p .agents/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .agents/skills/family-doctor-agent-skill/SKILL.md
```

Other agents following the open `AGENTS.md` format can read the root `AGENTS.md`, which points to `SKILL.md`, the evidence protocol, and the self-review protocol. No per-agent copy of the body is needed.

### Custom agent frameworks

Load the root `SKILL.md` as a system prompt or on-demand workflow, and keep `resources/protocols/`, `resources/templates/`, and `scripts/` as the accompanying file library. Start each session by reading the member directory's `member_index.md`; do not preload hardcoded medical facts into the system prompt.

## ⚖️ Disclaimer

This project supports research, health tracking, and structured communication with clinicians. It does not provide diagnosis, prescriptions, or final medical decisions. Seek emergency care for urgent red flags and follow a licensed clinician’s instructions for medication or treatment changes.

## 🤝 Contributing

Contributions to protocols, schemas, the calculator, and tests are welcome. Do not commit specific medical facts, fixed dose tables, or potentially outdated guideline summaries; improve the method for retrieving, citing, and recording them instead.

[MIT License](LICENSE)
