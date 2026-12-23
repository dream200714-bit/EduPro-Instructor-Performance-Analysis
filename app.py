import json
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="EduPro Studio", page_icon="🎨", layout="wide")

st.markdown('''
<div style="background:linear-gradient(120deg,#ff4b91 0%,#ff8c42 45%,#38bdf8 100%);padding:1.4rem 1.8rem;border-radius:16px;color:#fff;margin-bottom:1rem;">
  <h1 style="margin:0;font-size:2rem;">🎨 EduPro Studio — Instructor & Course Intelligence</h1>
  <p style="margin:0.3rem 0 0 0;">Interactive Leaderboard • Category Quality • Stipend & Impact Simulator</p>
</div>
''', unsafe_allow_html=True)

teachers = pd.read_csv("data/Teachers_Simulated.csv")
courses = pd.read_csv("data/Courses_Simulated.csv")
tx = pd.read_csv("data/Transactions_Simulated.csv")
joined = tx.merge(courses, on="CourseID", how="left").merge(teachers, on="TeacherID", how="left")

cats = st.sidebar.multiselect("Course Categories", sorted(joined["CourseCategory"].dropna().unique()), default=sorted(joined["CourseCategory"].dropna().unique()))
weight_rating = st.sidebar.slider("Impact Weight: Rating (%)", 10, 90, 60)
df = joined[joined["CourseCategory"].isin(cats)].copy()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Transactions", f"{len(df):,}")
c2.metric("Courses", f"{df['CourseID'].nunique()}")
c3.metric("Instructors", f"{df['TeacherID'].nunique()}")
c4.metric("Avg Course Rating", f"{df['CourseRating'].mean():.2f} / 5")

col1, col2 = st.columns(2)
cat_df = df.groupby("CourseCategory", as_index=False).agg(enrollments=("TransactionID", "count"), avg_rating=("CourseRating", "mean"))
col1.plotly_chart(px.bar(cat_df, x="CourseCategory", y="enrollments", color="avg_rating", color_continuous_scale="Turbo", title="Enrollments Colored by Rating"), use_container_width=True)
col2.plotly_chart(px.scatter(teachers, x="YearsOfExperience", y="TeacherRating", size="TeacherRating", color="Expertise", hover_name="TeacherName", title="Experience vs. Rating"), use_container_width=True)

lb = df.groupby(["TeacherID", "TeacherName", "Expertise"], as_index=False).agg(enrollments=("TransactionID", "count"), rating=("TeacherRating", "first"))
w = weight_rating / 100.0
lb["impact_score"] = (lb["rating"] * w + (lb["enrollments"] / max(lb["enrollments"].max(), 1)) * 5 * (1 - w)).round(2)
lb = lb.sort_values("impact_score", ascending=False)
st.subheader("🏆 Instructor Impact Leaderboard")
st.dataframe(lb, use_container_width=True)
