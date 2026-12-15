from datetime import date, timedelta
from chemsafe.database import make_session, Chemical, Action
from chemsafe.analytics import dashboard_metrics

def test_database_and_metrics(tmp_path):
    session = make_session(tmp_path / "test.db")
    session.add(Chemical(name="Fictional test substance"))
    session.add(Action(title="Test action", owner="Tester",
                       due_date=date.today()-timedelta(days=1), status="Open"))
    session.commit()
    metrics = dashboard_metrics(session)
    assert metrics["chemical_records"] == 1
    assert metrics["open_actions"] == 1
    assert metrics["overdue_actions"] == 1
    session.close()
