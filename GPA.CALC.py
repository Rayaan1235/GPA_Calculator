import streamlit as st


st.set_page_config(page_title="GPA / CGPA Calculator")

points_for_each_grade = {
    'A': 4.00, 'A-': 3.66, 'B+': 3.33, 'B': 3.00, 'B-': 2.60,
    'C+': 2.33, 'C': 2.00, 'C-': 1.66, 'D+': 1.30, 'D': 1.00, 'F': 0.00
}

st.title("GPA / CGPA Calculator")

mode = st.radio("Choose Calculation Type:", ["Semester GPA", "CGPA"], horizontal=True)

# ---------------- SEMESTER GPA ----------------
if mode == "Semester GPA":
    st.subheader("Semester GPA Calculator")

    with st.container():
        number_of_courses = st.number_input(
            "Number of Courses", min_value=1, max_value=50, value=4, step=1
        )

        total_credit_hours = 0.0
        total_grade_points = 0.0

        for i in range(1, number_of_courses + 1):
            with st.expander(f"Course {i} Details"):
                col1, col2 = st.columns(2)

                with col1:
                    credit_hours = st.number_input(
                        f"Credit Hours (Course {i})",
                        min_value=0.0, value=3.0, step=0.5, key=f"credit_{i}"
                    )

                with col2:
                    grade_letter = st.selectbox(
                        f"Letter Grade (Course {i})",
                        options=list(points_for_each_grade.keys()),
                        index=3, key=f"grade_{i}"
                    )

                if credit_hours > 0:
                    grade_point_value = points_for_each_grade[grade_letter]
                    total_credit_hours += credit_hours
                    total_grade_points += credit_hours * grade_point_value

        st.markdown("---")

        if st.button("Calculate Semester GPA"):
            if total_credit_hours > 0:
                semester_gpa = round(total_grade_points / total_credit_hours, 2)
                st.success(f"Your Semester GPA: {semester_gpa}**")
                st.info(f"Total Credit Hours: {round(total_credit_hours, 2)}  \n"
                        f"Total Grade Points (Σ credits × points): {round(total_grade_points, 2)}")
            else:
                st.error("Please enter at least one course with credit hours > 0.")


# ---------------- CGPA ----------------
elif mode == "CGPA":
    st.subheader("📙 Cumulative GPA (CGPA) Calculator")

    with st.container():
        number_of_semesters = st.number_input(
            "Number of Semesters", min_value=1, max_value=50, value=2, step=1
        )

        total_semester_credits = 0.0
        total_weighted_points = 0.0

        for s in range(1, number_of_semesters + 1):
            with st.expander(f"Semester {s} Details"):
                col1, col2 = st.columns(2)

                with col1:
                    semester_credit_hours = st.number_input(
                        f"Total Credit Hours (Semester {s})",
                        min_value=0.0, value=15.0, step=0.5, key=f"sem_credit_{s}"
                    )

                with col2:
                    semester_gpa = st.number_input(
                        f"GPA (Semester {s})",
                        min_value=0.0, max_value=4.0, value=3.0, step=0.01, key=f"sem_gpa_{s}"
                    )

                if semester_credit_hours > 0:
                    total_semester_credits += semester_credit_hours
                    total_weighted_points += semester_credit_hours * semester_gpa

        st.markdown("---")

        if st.button("Calculate CGPA"):
            if total_semester_credits > 0:
                cumulative_gpa = round(total_weighted_points / total_semester_credits, 2)
                st.success(f"Your CGPA: {cumulative_gpa}")
                st.info(f"Total Credits (All Semesters): {round(total_semester_credits, 2)}  \n"
                        f"Total Weighted Points (Σ credits × GPA): {round(total_weighted_points, 2)}")
            else:
                st.error("Please enter at least one semester with credit hours > 0.")
