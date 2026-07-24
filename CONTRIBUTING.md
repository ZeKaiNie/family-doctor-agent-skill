# Contributing to Family Doctor Agent Skill

We welcome all contributions to improve Family Doctor Agent Skill 3.0!

## How to Contribute

1. **Improve Evidence Protocols**: Improve retrieval, citation, uncertainty, and record-writing methods under `resources/protocols/`; do not add hardcoded medical knowledge files.
2. **Improve Python Calculations**: Add new modular functions in `scripts/clinical_calculator.py`.
3. **Enhance Markdown Schemas**: Refine templates under `resources/templates/`.

## Pull Request Guidelines

- Ensure `python -m pytest` passes before submitting.
- Maintain standardized ISO timestamp formatting (`YYYY-MM-DD`).
- Keep clear separation between patient-facing guidance and doctor-facing SBAR tickets.
