from datetime import date
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

import pandas as pd
import streamlit as st
import plotly.express as px
from sqlalchemy import select
from chemsafe.database import make_session, seed_demo, Chemical, RiskAssessment, Incident, Action
from chemsafe.analytics import dashboard_metrics, action_rows
from chemsafe.validation import required_text, validate_rating

st.set_page_config(page_title="ChemSafe Intelligence", page_icon="🧪", layout="wide")
st.title("🧪 ChemSafe Intelligence")
st.caption("Chemical safety records, assurance and management information — synthetic-data portfolio demonstrator.")
st.warning("Demonstration only. Not a safety instrument or legal-compliance assessment. Use fictional data only; do not enter sensitive or controlled information.")

session = make_session()
seed_demo(session)

pages = ["Dashboard", "Chemical register", "Risk assessments", "Incidents & near misses", "Corrective actions", "Export data"]
page = st.sidebar.radio("Navigation", pages)

if page == "Dashboard":
    st.subheader("Management overview")
    m = dashboard_metrics(session)
    cols = st.columns(5)
    for col, label, key in zip(cols, ["Chemical records", "Risk assessments", "Incidents", "Open actions", "Overdue actions"],
                               ["chemical_records", "risk_assessments", "incidents", "open_actions", "overdue_actions"]):
        col.metric(label, m[key])
    st.subheader("Corrective action status")
    actions = session.scalars(select(Action)).all()
    if actions:
        df = pd.DataFrame([{"Status": a.status, "Action": a.title} for a in actions])
        counts = df.groupby("Status").size().reset_index(name="Count")
        st.plotly_chart(px.bar(counts, x="Status", y="Count", title="Actions by status"), use_container_width=True)
    st.info("Indicators are descriptive counts only. They do not determine whether a workplace, substance or activity is safe.")

elif page == "Chemical register":
    st.subheader("Chemical register")
    with st.form("chemical_form", clear_on_submit=True):
        name = st.text_input("Substance / product name")
        identifier = st.text_input("Internal reference (optional)")
        location = st.text_input("Storage / work area label")
        hazard = st.text_area("Hazard classification summary (transcribe from an authoritative source)")
        sds = st.text_input("Safety Data Sheet reference")
        review = st.date_input("Next review date", value=date.today())
        submitted = st.form_submit_button("Add record")
    if submitted:
        try:
            session.add(Chemical(name=required_text(name, "Substance name"), identifier=identifier.strip(),
                                 location=location.strip(), hazard_summary=hazard.strip(),
                                 sds_reference=sds.strip(), review_date=review))
            session.commit()
            st.success("Record added.")
        except ValueError as e:
            st.error(str(e))
    records = session.scalars(select(Chemical).order_by(Chemical.name)).all()
    st.dataframe([{"Name": x.name, "Reference": x.identifier, "Area": x.location,
                   "Hazard summary": x.hazard_summary, "SDS reference": x.sds_reference,
                   "Review date": x.review_date} for x in records], use_container_width=True)

elif page == "Risk assessments":
    st.subheader("Risk assessment register")
    st.caption("Record an assessment completed and approved by a competent person. The application does not calculate or approve risk.")
    with st.form("risk_form", clear_on_submit=True):
        activity = st.text_input("Activity")
        area = st.text_input("Work area")
        hazards = st.text_area("Identified hazards")
        controls = st.text_area("Existing control measures")
        c1, c2 = st.columns(2)
        likelihood = c1.selectbox("Assessor-entered likelihood rating (1–5)", [1,2,3,4,5])
        severity = c2.selectbox("Assessor-entered severity rating (1–5)", [1,2,3,4,5])
        assessor = st.text_input("Assessor / responsible person")
        review = st.date_input("Review date", value=date.today())
        submitted = st.form_submit_button("Save assessment")
    if submitted:
        try:
            session.add(RiskAssessment(activity=required_text(activity, "Activity"), area=area,
                hazards=required_text(hazards, "Identified hazards"), controls=controls,
                likelihood=validate_rating(likelihood, "Likelihood"), severity=validate_rating(severity, "Severity"),
                assessor=required_text(assessor, "Assessor"), review_date=review))
            session.commit()
            st.success("Assessment record saved. Competent-person review and approval remain external responsibilities.")
        except ValueError as e:
            st.error(str(e))
    records = session.scalars(select(RiskAssessment).order_by(RiskAssessment.review_date)).all()
    st.dataframe([{"Activity": x.activity, "Area": x.area, "Hazards": x.hazards,
                   "Controls": x.controls, "Likelihood (entered)": x.likelihood,
                   "Severity (entered)": x.severity, "Assessor": x.assessor,
                   "Review date": x.review_date} for x in records], use_container_width=True)

elif page == "Incidents & near misses":
    st.subheader("Incident and near-miss log")
    with st.form("incident_form", clear_on_submit=True):
        event_date = st.date_input("Event date", value=date.today())
        category = st.selectbox("Category", ["Near miss", "Spill / release", "Exposure concern", "Equipment / facility", "Other"])
        area = st.text_input("Area")
        description = st.text_area("Factual event description")
        response = st.text_area("Immediate response recorded")
        status = st.selectbox("Status", ["Open", "Under review", "Closed"])
        submitted = st.form_submit_button("Log event")
    if submitted:
        try:
            session.add(Incident(event_date=event_date, category=category, area=area,
                description=required_text(description, "Event description"),
                immediate_response=response, status=status))
            session.commit()
            st.success("Event recorded.")
        except ValueError as e:
            st.error(str(e))
    records = session.scalars(select(Incident).order_by(Incident.event_date.desc())).all()
    st.dataframe([{"Date": x.event_date, "Category": x.category, "Area": x.area,
                   "Description": x.description, "Response": x.immediate_response, "Status": x.status}
                  for x in records], use_container_width=True)

elif page == "Corrective actions":
    st.subheader("Corrective action tracker")
    with st.form("action_form", clear_on_submit=True):
        title = st.text_input("Action")
        owner = st.text_input("Owner")
        due = st.date_input("Due date", value=date.today())
        source = st.text_input("Originating record / reference")
        status = st.selectbox("Status", ["Open", "In progress", "Closed"])
        submitted = st.form_submit_button("Add action")
    if submitted:
        try:
            session.add(Action(title=required_text(title, "Action"), owner=required_text(owner, "Owner"),
                               due_date=due, source=source, status=status))
            session.commit()
            st.success("Action added.")
        except ValueError as e:
            st.error(str(e))
    st.dataframe(pd.DataFrame(action_rows(session)), use_container_width=True)

elif page == "Export data":
    st.subheader("Export demonstration records")
    for label, model, columns in [
        ("Chemical register", Chemical, ["id","name","identifier","location","hazard_summary","sds_reference","review_date"]),
        ("Risk assessments", RiskAssessment, ["id","activity","area","hazards","controls","likelihood","severity","assessor","review_date"]),
        ("Incidents", Incident, ["id","event_date","category","area","description","immediate_response","status"]),
        ("Corrective actions", Action, ["id","title","owner","due_date","status","source"])
    ]:
        rows = session.scalars(select(model)).all()
        df = pd.DataFrame([{c: getattr(r,c) for c in columns} for r in rows])
        st.download_button(f"Download {label} CSV", df.to_csv(index=False), file_name=label.lower().replace(" ","_")+".csv", mime="text/csv")

st.sidebar.divider()
st.sidebar.caption("ChemSafe Intelligence v1.0.0 · Local SQLite database")
