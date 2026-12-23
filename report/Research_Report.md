# Research Report — EduPro Studio

## 1. Objective
Build an interpretable, visually compelling analytics workflow to evaluate instructor performance, course quality, and enrollment concentration on EduPro.

## 2. Architecture & Data Governance
- Joins `Transactions_Simulated.csv`, `Courses_Simulated.csv`, and `Teachers_Simulated.csv` on `CourseID` and `TeacherID`, while retaining `Users_Provided_Cleaned.csv` without PII exposure.
- Computes a tunable **Impact Score** balancing teaching ratings and enrollment reach.

## 3. Visual & Statistical Insights
- See `category_ratings.png`, `top_instructors.png`, and `experience_vs_rating.png` in `report/` and `outputs/`.
