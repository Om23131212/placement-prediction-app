import streamlit as st
import pandas as pd
from xgboost import XGBClassifier

# -------------------------------
# LOAD DATA
# -------------------------------
df = pd.read_csv("campus.csv")

# -------------------------------
# PREPROCESSING
# -------------------------------
# fill missing salary
df['salary_package_lpa'].fillna(df['salary_package_lpa'].mean(), inplace=True)

# encoding
df = pd.get_dummies(df, columns=['branch', 'college_tier'], drop_first=True)

# features and target
X = df.drop(['placement_status', 'salary_package_lpa'], axis=1)
y = df['placement_status']

# -------------------------------
# TRAIN MODEL
# -------------------------------
model = XGBClassifier(eval_metric='logloss')
model.fit(X, y)

# -------------------------------
# UI DESIGN
# -------------------------------
st.title("🎓 Placement Prediction App")

st.write("Enter student details:")

cgpa = st.slider("CGPA", 0.0, 10.0, 7.0)
internships = st.slider("Internships", 0, 5, 1)
projects = st.slider("Projects", 0, 10, 2)
coding = st.slider("Coding Skills", 0.0, 10.0, 5.0)
dsa = st.slider("DSA Score", 0.0, 10.0, 5.0)
aptitude = st.slider("Aptitude Score", 0.0, 10.0, 5.0)
communication = st.slider("Communication Skills", 0.0, 10.0, 5.0)
ml = st.slider("ML Knowledge", 0.0, 10.0, 5.0)

# -------------------------------
# INPUT DATAFRAME (IMPORTANT FIX)
# -------------------------------
input_data = {
    'cgpa': cgpa,
    'internships': internships,
    'projects_count': projects,
    'coding_skills': coding,
    'dsa_score': dsa,
    'aptitude_score': aptitude,
    'communication_skills': communication,
    'ml_knowledge': ml,
    'backlogs': 0,
    'certifications': 0,
    'hackathons': 0,
    'open_source_contributions': 0,
    'extracurriculars': 0
}

input_df = pd.DataFrame([input_data])

# match training columns
input_df = input_df.reindex(columns=X.columns, fill_value=0)

# -------------------------------
# PREDICTION
# -------------------------------
if st.button("Predict"):
    result = model.predict(input_df)

    if result[0] == 1:
        st.success("✅ You are likely to be Placed!")
    else:
        st.error("❌ Not likely to be placed")