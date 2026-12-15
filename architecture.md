# Architecture

The application is a small, local, layered demonstrator:

1. **Presentation:** Streamlit pages and forms in `app.py`.
2. **Application/data access:** SQLAlchemy ORM models and SQLite session creation in `chemsafe.database`.
3. **Validation:** `chemsafe.validation` checks required fields and rating ranges. It does not assess hazards.
4. **Analytics:** `chemsafe.analytics` calculates descriptive counts and overdue action totals.
5. **Persistence:** local SQLite file under `data/`.

## Trust boundaries and limitations

- All demonstration records are fictional.
- The application does not ingest or interpret SDS files.
- Hazard labels are user-entered summaries and must be verified against authoritative documentation.
- Risk ratings are entered by the assessor; the software does not compute a safety decision.
- No AI model is included in v1.0.0. This avoids implying that automated pattern recognition can approve safety decisions.
- No authentication, multi-user authorisation, encryption-at-rest, immutable audit log, backup process or formal validation is implemented. Do not deploy for operational use.
