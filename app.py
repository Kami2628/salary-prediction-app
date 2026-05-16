import streamlit as st

# -------------------------
# TITLE
# -------------------------
st.title("💰 Salary Prediction App")
st.write("Enter employee details to predict salary")

# -------------------------
# AGE INPUT
# -------------------------
age = st.number_input(
    "Enter Age",
    min_value=16,
    max_value=60,
    value=22,
    step=1
)

# -------------------------
# GENDER INPUT
# -------------------------
gender = st.selectbox(
    "Select Gender",
    ["Male", "Female"]
)

# -------------------------
# EXPERIENCE RULE
# -------------------------
min_allowed_age = 20
max_experience = max(age - min_allowed_age, 0)

if age <= min_allowed_age:
    st.warning("⚠ Experience not allowed for age 20 or below.")
    experience = 0.0
else:
    experience = st.number_input(
        "Years of Experience",
        min_value=0.0,
        max_value=float(max_experience),
        value=0.0,
        step=0.5
    )

# -------------------------
# EDUCATION RESTRICTION BASED ON AGE
# -------------------------
if age <= 18:
    education_options = ["High School"]

elif 19 <= age <= 22:
    education_options = ["High School", "Bachelor"]

elif 23 <= age <= 27:
    education_options = ["Bachelor", "Master"]

else:
    education_options = ["Bachelor", "Master", "PhD"]

education = st.selectbox(
    "Education Level",
    education_options
)

# -------------------------
# JOB TITLE INPUT
# -------------------------
job_title = st.selectbox(
    "Select Job Title",
    [
        "Intern",
        "Junior Developer",
        "Software Engineer",
        "Web Developer",
        "Data Analyst",
        "Data Scientist",
        "Machine Learning Engineer",
        "AI Engineer",
        "Backend Developer",
        "Frontend Developer",
        "Full Stack Developer",
        "Project Manager",
        "DevOps Engineer",
        "System Administrator",
        "UI/UX Designer"
    ]
)

# -------------------------
# PREDICTION BUTTON
# -------------------------
if st.button("Predict Salary"):

    # BLOCK INVALID AGE
    if age <= min_allowed_age:
        st.error("❌ Cannot predict salary for age 20 or below.")

    else:
        # -------------------------
        # BASE SALARY
        # -------------------------
        salary = 20000

        # EXPERIENCE IMPACT
        salary += experience * 5000

        # EDUCATION IMPACT
        education_bonus = {
            "High School": 0,
            "Bachelor": 5000,
            "Master": 10000,
            "PhD": 20000
        }
        salary += education_bonus.get(education, 0)

        # JOB TITLE IMPACT
        job_bonus = {
            "Intern": 0,
            "Junior Developer": 5000,
            "Software Engineer": 15000,
            "Web Developer": 10000,
            "Data Analyst": 12000,
            "Data Scientist": 25000,
            "Machine Learning Engineer": 30000,
            "AI Engineer": 35000,
            "Backend Developer": 18000,
            "Frontend Developer": 15000,
            "Full Stack Developer": 20000,
            "Project Manager": 30000,
            "DevOps Engineer": 22000,
            "System Administrator": 12000,
            "UI/UX Designer": 14000
        }
        salary += job_bonus.get(job_title, 0)

        # GENDER BONUS
        gender_bonus = {
            "Male": 2000,
            "Female": 2500
        }
        salary += gender_bonus.get(gender, 0)

        # -------------------------
        # RESULT
        # -------------------------
        st.success(f"💰 Predicted Salary: {int(salary)}")