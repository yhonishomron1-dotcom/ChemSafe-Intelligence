"""SQLite persistence for the ChemSafe demonstration."""
from pathlib import Path
from datetime import date, datetime
from sqlalchemy import create_engine, String, Integer, Date, DateTime, Text, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

class Base(DeclarativeBase):
    pass

class Chemical(Base):
    __tablename__ = "chemicals"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(160))
    identifier: Mapped[str] = mapped_column(String(80), default="")
    location: Mapped[str] = mapped_column(String(120), default="")
    hazard_summary: Mapped[str] = mapped_column(String(300), default="")
    sds_reference: Mapped[str] = mapped_column(String(200), default="")
    review_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class RiskAssessment(Base):
    __tablename__ = "risk_assessments"
    id: Mapped[int] = mapped_column(primary_key=True)
    activity: Mapped[str] = mapped_column(String(180))
    area: Mapped[str] = mapped_column(String(120), default="")
    hazards: Mapped[str] = mapped_column(Text)
    controls: Mapped[str] = mapped_column(Text)
    likelihood: Mapped[int] = mapped_column(Integer)
    severity: Mapped[int] = mapped_column(Integer)
    assessor: Mapped[str] = mapped_column(String(120))
    review_date: Mapped[date] = mapped_column(Date)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class Incident(Base):
    __tablename__ = "incidents"
    id: Mapped[int] = mapped_column(primary_key=True)
    event_date: Mapped[date] = mapped_column(Date)
    category: Mapped[str] = mapped_column(String(80))
    area: Mapped[str] = mapped_column(String(120), default="")
    description: Mapped[str] = mapped_column(Text)
    immediate_response: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(40), default="Open")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class Action(Base):
    __tablename__ = "actions"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(180))
    owner: Mapped[str] = mapped_column(String(120))
    due_date: Mapped[date] = mapped_column(Date)
    status: Mapped[str] = mapped_column(String(40), default="Open")
    source: Mapped[str] = mapped_column(String(120), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

def make_session(db_path: str | Path = "data/chemsafe.db"):
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(f"sqlite:///{path.as_posix()}", future=True)
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine, expire_on_commit=False)()

def seed_demo(session):
    """Insert clearly fictional demo records only when the database is empty."""
    if session.scalar(select(Chemical.id).limit(1)) is not None:
        return
    session.add_all([
        Chemical(name="Demo cleaning solution", identifier="DEMO-001",
                 location="Training laboratory", hazard_summary="Fictional irritant classification for UI demonstration",
                 sds_reference="DEMO-SDS-001", review_date=date(2027, 6, 1)),
        Chemical(name="Demo laboratory solvent", identifier="DEMO-002",
                 location="Training store", hazard_summary="Fictional flammable classification for UI demonstration",
                 sds_reference="DEMO-SDS-002", review_date=date(2027, 5, 1)),
    ])
    session.add_all([
        RiskAssessment(activity="Demonstration sample transfer", area="Training laboratory",
                       hazards="Fictional splash exposure scenario", controls="Use locally approved procedures; competent review required",
                       likelihood=2, severity=3, assessor="Demo assessor", review_date=date(2027, 3, 1)),
    ])
    session.add_all([
        Incident(event_date=date(2026, 10, 12), category="Near miss", area="Training laboratory",
                 description="Fictional near-miss record for dashboard demonstration.",
                 immediate_response="Area secured and supervisor notified.", status="Under review")
    ])
    session.add_all([
        Action(title="Review demonstration laboratory signage", owner="Demo owner",
               due_date=date(2027, 1, 15), status="Open", source="Demo inspection")
    ])
    session.commit()
