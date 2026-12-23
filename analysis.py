import json
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def main():
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("report", exist_ok=True)

    users = pd.read_csv("data/Users_Provided_Cleaned.csv")
    teachers = pd.read_csv("data/Teachers_Simulated.csv")
    courses = pd.read_csv("data/Courses_Simulated.csv")
    tx = pd.read_csv("data/Transactions_Simulated.csv")

    assert {"TransactionID", "CourseID", "TeacherID"}.issubset(tx.columns)
    joined = tx.merge(courses, on="CourseID", how="left").merge(teachers, on="TeacherID", how="left")

    cat_summary = joined.groupby("CourseCategory", as_index=False).agg(
        transactions=("TransactionID", "count"),
        avg_course_rating=("CourseRating", "mean"),
        avg_teacher_rating=("TeacherRating", "mean"),
    ).sort_values("transactions", ascending=False)
    cat_summary.to_csv("outputs/category_summary.csv", index=False)

    leaderboard = joined.groupby(["TeacherID", "TeacherName", "Expertise", "YearsOfExperience"], as_index=False).agg(
        enrollments=("TransactionID", "count"),
        teacher_rating=("TeacherRating", "first"),
        avg_course_rating=("CourseRating", "mean"),
    ).sort_values(["enrollments", "teacher_rating"], ascending=False)
    leaderboard["impact_score"] = (
        leaderboard["teacher_rating"] * 0.6
        + (leaderboard["enrollments"] / leaderboard["enrollments"].max()) * 5 * 0.4
    ).round(2)
    leaderboard.to_csv("outputs/instructor_leaderboard.csv", index=False)

    kpi = {
        "users_rows": int(len(users)),
        "teachers_rows": int(len(teachers)),
        "courses_rows": int(len(courses)),
        "transactions_rows": int(len(tx)),
        "avg_teacher_rating": round(float(teachers["TeacherRating"].mean()), 3),
        "avg_course_rating": round(float(courses["CourseRating"].mean()), 3),
        "experience_rating_corr": round(float(teachers["YearsOfExperience"].corr(teachers["TeacherRating"])), 3),
    }
    with open("outputs/kpi_summary.json", "w") as f:
        json.dump(kpi, f, indent=2)
    print("Analysis complete. KPIs:", kpi)

if __name__ == "__main__":
    main()
