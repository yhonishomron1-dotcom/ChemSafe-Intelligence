# ChemSafe Intelligence

**A synthetic-data chemical safety management and assurance demonstrator.**

ChemSafe Intelligence is a local Python application for recording chemical inventory metadata, documenting workplace risk assessments, logging safety observations/incidents, tracking corrective actions and producing management summaries.

> **Important scope limitation:** This is a portfolio demonstrator, not a safety instrument, legal-compliance determination, exposure model, SDS repository, or substitute for competent professional assessment. It does not calculate explosive properties, energetic-material formulations, process conditions, compatibility, safe quantities, or handling instructions. Do not enter classified, export-controlled, sensitive, or real site information. The included records are fictional.

## Features

- Chemical register with hazard classification and SDS reference fields
- Risk assessment records with human-entered likelihood/severity ratings
- Incident and near-miss logging
- Corrective action tracking and overdue-action reporting
- Dashboard summaries and CSV exports
- SQLite persistence
- Basic validation and automated tests
- GitHub Actions test workflow

## Quick start (Windows 11)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Then open the local address printed by Streamlit (normally `http://localhost:8501`).

If Python 3.12 is not installed, Python 3.11 is also suitable.

## Run tests

```powershell
pip install -e ".[dev]"
pytest
```

## Repository layout

```text
ChemSafe_Intelligence/
├── app.py
├── pyproject.toml
├── requirements.txt
├── src/chemsafe/
│   ├── __init__.py
│   ├── database.py
│   ├── validation.py
│   └── analytics.py
├── tests/
├── data/
├── docs/
└── .github/workflows/tests.yml
```

## Data and privacy

The application stores its SQLite database locally in `data/chemsafe.db`. The database is created automatically on first launch. The app is intended for local demonstration with fictional data. Do not use it for operational safety decisions or store personal, commercially sensitive, classified, or controlled information.

## Safety and regulatory context

The app provides fields that can help organise records relevant to workplace chemical safety management. It does not establish compliance with COSHH, DSEAR, REACH, CLP, the Explosives Regulations 2014, or any other legal regime. Applicability and legal duties depend on the actual workplace, substances, activities and competent assessment. Consult current HSE guidance and qualified specialists.

## Suggested future engineering work

- Role-based access control and authentication
- Immutable audit/event history
- Document upload with malware scanning and controlled access
- Approval workflows and electronic signatures
- Backups, migrations and recovery testing
- Formal threat modelling and security testing
- Integration with validated document and training systems

## Licence

MIT for this demonstration code. See `LICENSE`.
