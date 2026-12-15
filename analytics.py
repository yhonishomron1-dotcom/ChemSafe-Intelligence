"""Descriptive management indicators; not predictive safety judgements."""
from datetime import date
from sqlalchemy import select
from .database import Chemical, RiskAssessment, Incident, Action

def dashboard_metrics(session, today=None):
    today = today or date.today()
    chemicals = session.scalars(select(Chemical)).all()
    risks = session.scalars(select(RiskAssessment)).all()
    incidents = session.scalars(select(Incident)).all()
    actions = session.scalars(select(Action)).all()
    overdue = [a for a in actions if a.status.lower() != "closed" and a.due_date < today]
    return {
        "chemical_records": len(chemicals),
        "risk_assessments": len(risks),
        "incidents": len(incidents),
        "open_actions": sum(a.status.lower() != "closed" for a in actions),
        "overdue_actions": len(overdue),
    }

def action_rows(session, today=None):
    today = today or date.today()
    rows = session.scalars(select(Action).order_by(Action.due_date)).all()
    return [{
        "ID": a.id, "Action": a.title, "Owner": a.owner,
        "Due date": a.due_date.isoformat(), "Status": a.status,
        "Overdue": a.status.lower() != "closed" and a.due_date < today,
        "Source": a.source
    } for a in rows]
