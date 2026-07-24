<div align="center">

# 🩺 Family Doctor Agent Skill

### A protocol layer for live evidence, persistent records, and instant cross-window handoff

<p>
  <a href="https://github.com/ZeKaiNie/family-doctor-agent-skill/actions"><img src="https://img.shields.io/badge/Agent%20Skills-compatible-6f42c1?style=flat" alt="Agent Skills compatible"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2ea44f?style=flat" alt="MIT License"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.9%2B-3776ab?style=flat&logo=python&logoColor=white" alt="Python 3.9+"></a>
  <a href="https://github.com/ZeKaiNie/family-doctor-agent-skill/pulls"><img src="https://img.shields.io/badge/PRs-welcome-8957e5?style=flat" alt="PRs welcome"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/中文-README-f1e05a?style=flat" alt="Chinese README"></a>
</p>

<p>
  <a href="#-why-a-protocol-layer">Why a protocol layer</a> •
  <a href="#-five-stage-workflow">Workflow</a> •
  <a href="#-core-capabilities">Capabilities</a> •
  <a href="#-quick-start">Quick start</a> •
  <a href="#-compatibility-installation">Compatibility</a> •
  <a href="#-roadmap">Roadmap</a> •
  <a href="#-faq">FAQ</a>
</p>

<sub>Protocol layer, not a medical knowledge base · live evidence · persistent records · instant context · pre-delivery review</sub>

</div>

---

## 💡 Why a protocol layer?

Family Doctor Agent Skill is **not a medical knowledge base**. It is a workflow layer that standardizes how an agent works:

| Traditional medical AI | This project |
| :--- | :--- |
| Facts are hardcoded in prompts or files and become stale | **Live evidence**: retrieve and cite current sources for doses, safety, interactions, guidelines, and time-sensitive conclusions |
| Chat memory is the only context | **Persistent local records**: store identity, timelines, active interventions, SOAP, and SBAR in Markdown schemas |
| A new window means repeating the history | **Read-on-open**: start with `member_index.md` and rebuild the full record |
| The model calculates examination, dose, or metabolic numbers by hand | **Python calculator**: inputs, units, and outputs stay traceable |
| The model delivers an apparently complete answer immediately | **Pre-delivery review**: check sources, numbers, consistency, red-team alternatives, uncertainty, and red flags |

Medical knowledge changes and models can be wrong. This repository therefore stores protocols, data structures, a calculator, and tests—not hardcoded medical facts.

## 🏛️ Five-stage workflow

```mermaid
flowchart TD
    A[New session / question / report] --> S0[Stage 0: Read member_index.md<br/>Rebuild local record]
    S0 --> S1[Stage 1: Intent classification and research plan<br/>No knowledge-base mounting]
    S1 --> S2[Stage 2: Live evidence retrieval<br/>Authority + date + link]
    S2 --> S3[Stage 3: Three-dimensional process audit<br/>Checklist + calculator]
    S3 --> S35[Stage 3.5: Pre-delivery self-review<br/>Sources / numbers / consistency / red-team / red flags]
    S35 --> S4[Stage 4: Patient version + SBAR<br/>Timestamped write-back and index update]
    S4 --> A
```

The five intent dimensions—clinical, wellness/nutrition, cognition/learning, fitness, and life stage—help plan research only. They are not a disease list or a repository knowledge taxonomy.

## 🔥 Core capabilities

- 🔎 **Live, cited evidence**<br>
  [`evidence_sourcing.md`](resources/protocols/evidence_sourcing.md) defines when live retrieval is mandatory, source priority, citation fields, and how to handle uncertainty.

- 🗂️ **Persistent local records**<br>
  [`member_index.md`](resources/templates/member_index.md) is the entry manifest for the profile, timeline, active interventions, SOAP, and SBAR files.

- ⚡ **Read-on-open context**<br>
  Every new agent or window reads the index first, then expands the latest files it needs. Stored history does not need to be repeated.

- 🧮 **Rigorous numerical calculation**<br>
  `clinical_calculator.py` covers eGFR, BMI/BMR/TDEE, protein distribution, sleep/circadian risk, and cognitive arousal risk with traceable inputs and outputs.

- 🧭 **Three-dimensional process audit**<br>
  The agent checks pharmacology/organ safety, nutrition/biochemical interactions, and metabolic/systemic stress through questions and current evidence—not fixed fact tables.

- 🛡️ **Pre-delivery self-review**<br>
  [`self_review.md`](resources/protocols/self_review.md) checks sources, recalculates numbers, tests record consistency, asks a red-team question, and reviews uncertainty and red flags.

- 🧾 **Dual-track delivery**<br>
  Produce both a plain-language patient/family action plan and a structured SBAR clinician brief, then write the timestamped result back to the local record.

## 📁 Record reading order

```text
member_index.md
  → family_member_profile.md + active_interventions.md
  → expand timeline / SOAP / SBAR as needed
  → research, calculate, and respond
  → write back and update member_index.md
```

## 🚀 Quick start

```bash
git clone https://github.com/ZeKaiNie/family-doctor-agent-skill.git
cd family-doctor-agent-skill
python scripts/clinical_calculator.py
python -m pytest -q
```

For each person, create a local record directory from:

```text
resources/templates/member_index.md
resources/templates/family_member_profile.md
resources/templates/active_interventions.md
resources/templates/health_timeline_log.md
```

Every new session reads the index first. Follow the evidence protocol whenever a medical conclusion is needed.

## 🔌 Compatibility installation

This project uses the interoperable `SKILL.md` format and keeps a root `AGENTS.md` as the cross-agent entry point. Do not copy the body for each harness: let each tool discover the same `SKILL.md`, or point to it with a symlink/path reference.

<details>
<summary><b>Claude Code</b></summary>

Shared project installation:

```bash
mkdir -p .claude/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .claude/skills/family-doctor-agent-skill/SKILL.md
```

User-wide location: `~/.claude/skills/family-doctor-agent-skill/`. Use `/skills` to verify discovery.

</details>

<details>
<summary><b>Gemini CLI / Antigravity</b></summary>

Gemini CLI supports project `.gemini/skills/`, user `~/.gemini/skills/`, and the interoperable `.agents/skills/` alias. Antigravity commonly uses `~/.gemini/antigravity/skills/`.

```bash
mkdir -p .gemini/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .gemini/skills/family-doctor-agent-skill/SKILL.md
```

Verify with `/skills list` in Gemini CLI and enable/trust Skills if required.

</details>

<details>
<summary><b>Cursor</b></summary>

Cursor's project rule entry point is `.cursor/rules/`. To avoid a second body, add `SKILL.md` as project context; if your team uses file-based rules, create a symlink in `.cursor/rules/` pointing to the root `SKILL.md`. The root `AGENTS.md` remains the general project rule.

</details>

<details>
<summary><b>Codex and other AGENTS.md-compatible agents</b></summary>

Codex project skills live in `.agents/skills/`, with user skills in `~/.agents/skills/`:

```bash
mkdir -p .agents/skills/family-doctor-agent-skill
ln -s ../../../SKILL.md .agents/skills/family-doctor-agent-skill/SKILL.md
```

Other agents that follow the open `AGENTS.md` format can read the root `AGENTS.md` directly.

</details>

<details>
<summary><b>Custom agent frameworks</b></summary>

Load the root `SKILL.md` as a system prompt or on-demand workflow, and keep `resources/protocols/`, `resources/templates/`, and `scripts/` as the accompanying file library. Start by reading each member directory's `member_index.md`.

</details>

## 🗺️ Roadmap

- [ ] Add more verifiable calculator functions and tests
- [ ] Add more agent compatibility entry points and discovery examples
- [ ] Expand example record sets without hardcoding medical knowledge
- [ ] Publish more language versions of the protocols and templates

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
<summary><b>Will my private health data be uploaded?</b></summary>

No. The project defines local record structures and does not automatically upload patient data. Users control local files, permissions, backups, and redaction.

</details>

<details>
<summary><b>Why not include a medical knowledge base?</b></summary>

Medical knowledge changes and depends on population, region, and time. The project standardizes live retrieval, citations, record keeping, and output review instead of maintaining stale fact tables.

</details>

<details>
<summary><b>Can it replace a doctor?</b></summary>

No. It supports research, health tracking, and structured communication with clinicians; it does not provide diagnosis, prescriptions, or final medical decisions.

</details>

<details>
<summary><b>Are the five intent dimensions five medical knowledge bases?</b></summary>

No. They only help plan the research scope. Medical conclusions must be retrieved for the current question.

</details>

## ⚖️ Disclaimer

This project supports research, health tracking, and structured communication with clinicians. It does not provide diagnosis, prescriptions, or final medical decisions. Seek emergency care for urgent red flags and follow a licensed clinician's instructions for medication or treatment changes.

## 🤝 Contributing & License

Contributions to protocols, schemas, the calculator, and tests are welcome. Do not commit specific medical facts, fixed dose tables, or outdated guideline summaries; improve the method for retrieving, citing, and recording them instead.

[MIT License](LICENSE)

<div align="center">
  <sub>Built for durable context, cautious evidence, and better handoffs.</sub>
</div>
