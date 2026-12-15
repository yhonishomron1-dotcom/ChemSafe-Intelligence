# ChemSafe Intelligence

## Industrial Chemical Safety and Compliance Management Platform

**A synthetic-data chemical safety management and assurance demonstrator.**

ChemSafe Intelligence is a Python-based application designed to demonstrate chemical safety management, risk assessment workflows, incident recording, corrective action tracking, and compliance-oriented record management within laboratory and industrial environments.

The application provides a structured framework for managing chemical inventory metadata, documenting workplace risk assessments, logging safety observations and incidents, tracking corrective actions, and producing management summaries through an interactive dashboard.

> **Important Scope Limitation**
>
> This project is a software engineering portfolio demonstrator and educational application. It is **not** a safety instrument, compliance determination system, exposure model, SDS repository, legal-compliance tool, or substitute for competent professional assessment.
>
> It does not calculate explosive properties, energetic-material formulations, process conditions, compatibility assessments, safe handling quantities, or operational instructions.
>
> Do not enter classified, export-controlled, commercially sensitive, personal, or real operational data. All included records are fictional and intended solely for demonstration purposes.

---

## Key Capabilities

- Chemical Register Management
- Risk Assessment Recording
- Incident and Near-Miss Logging
- Corrective Action Tracking
- Dashboard Analytics
- CSV Data Export
- SQLite Data Persistence
- Automated Testing
- GitHub Actions Integration

---

## Features

### Chemical Register

- Record chemical inventory metadata
- Store hazard classification information
- Reference associated SDS documentation
- Maintain centralised chemical records

### Risk Assessment Management

- Record workplace hazards
- Capture likelihood and severity ratings
- Document controls and mitigations
- Review assessment records

### Incident Management

- Log incidents and near misses
- Record safety observations
- Track investigation status
- Support trend analysis

### Corrective Action Tracking

- Create corrective actions
- Monitor completion status
- Identify overdue actions
- Support management reporting

### Analytics Dashboard

- Incident summaries
- Risk assessment metrics
- Corrective action statistics
- CSV export functionality

### Data Storage

- Local SQLite database
- Automatic database creation
- Persistent record storage
- Demonstration data support

---

## Technology Stack

- Python
- Streamlit
- SQLite
- SQLAlchemy
- Pandas
- Pytest
- GitHub Actions

---

## Quick Start (Windows 11)

### Create Virtual Environment

```powershell
py -3.12 -m venv .venv
```

### Activate Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Start Application

```powershell
streamlit run app.py
```

Then open the local address displayed by Streamlit, typically:

```text
http://localhost:8501
```

Python 3.11 is also supported.

---

## Running Tests

Install development dependencies:

```powershell
pip install -e ".[dev]"
```

Run the test suite:

```powershell
pytest
```

---

## Repository Structure

```text
ChemSafe-Intelligence/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── docs/
│   ├── architecture.md
│   └── test-plan.md
│
├── src/
│   └── chemsafe/
│       ├── __init__.py
│       ├── database.py
│       ├── validation.py
│       └── analytics.py
│
├── tests/
│   ├── test_database_analytics.py
│   └── test_validation.py
│
├── app.py
├── README.md
├── requirements.txt
├── pyproject.toml
├── LICENSE
└── .gitignore
```

---

## Data and Privacy

The application stores information locally using SQLite.

Database creation occurs automatically during first launch.

The application is intended exclusively for demonstration purposes using fictional records.

Do not store:

- Personal information
- Commercially sensitive information
- Classified information
- Export-controlled information
- Real operational safety records

---

## Safety and Regulatory Context

The application provides a framework for organising chemical safety documentation and records.

The software does **not** establish compliance with:

- COSHH
- DSEAR
- REACH
- CLP
- Explosives Regulations 2014
- Any other national or international regulatory framework

Regulatory compliance depends upon competent assessment, current legislation, workplace-specific controls, and qualified professionals.

Users should consult current HSE guidance and appropriate subject matter experts.

---

## Suggested Future Engineering Work

### Version 1.1

- Chemical search and filtering
- Enhanced dashboard analytics
- Equipment inspection records
- SDS reference management
- PDF reporting

### Version 2.0

- Authentication and role management
- Approval workflows
- Electronic signatures
- Enhanced audit trails
- Backup and recovery support

### Long-Term Development

- Role-based access control
- Immutable event history
- Document upload and management
- Controlled access permissions
- Threat modelling and security testing
- Database migration support
- Advanced analytics and reporting
- Integration with learning and training systems

---

## Disclaimer

This repository demonstrates software engineering, data management, reporting, and analytics concepts within a chemical safety context.

It is not validated operational software and must not be relied upon for chemical safety decisions, regulatory compliance determinations, engineering calculations, or workplace risk management activities.

---

## Licence

Released under the MIT License.

See the `LICENSE` file for details.

---

## Author

**Yhoni D. Shomron**

Analytical Scientist | Quality Professional | Scientific Computing | Python Development | Industrial Systems Modelling
