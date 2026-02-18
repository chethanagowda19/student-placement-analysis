import streamlit as st
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
# ================= ADMIN PANEL =================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

st.sidebar.title("Admin Panel")

username = st.sidebar.text_input("Username")
password = st.sidebar.text_input("Password", type="password")

if st.sidebar.button("Login"):
    if username == "admin" and password == "1234":
        st.session_state.logged_in = True
        st.sidebar.success("Login Successful")
    else:
        st.sidebar.error("Invalid Login")

if st.session_state.logged_in:
    st.sidebar.header("Upload New Dataset")

    uploaded_file = st.sidebar.file_uploader("Upload CSV File", type=["csv"])

    if uploaded_file:
        data = pd.read_csv(uploaded_file)
        st.success("New Dataset Uploaded!")
        st.write("Preview of Uploaded Data")
        st.dataframe(data.head())

# Load dataset
data = pd.read_csv("student_data.csv")

# Encode categorical data
le = LabelEncoder()
data['Placement'] = le.fit_transform(data['Placement'])
data['Internship_Experience'] = le.fit_transform(data['Internship_Experience'])

# Features & target
X = data.drop(['College_ID', 'Placement'], axis=1)
y = data['Placement']

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# App UI
st.title("🎓 Student Placement Prediction App")

st.write("Enter Student Details:")

iq = st.slider("IQ", 80, 150, 100)
prev_sem = st.slider("Previous Semester Result", 4.0, 10.0, 6.0)
cgpa = st.slider("CGPA", 4.0, 10.0, 7.0)
academic = st.slider("Academic Performance", 40, 100, 70)
internship = st.selectbox("Internship Experience", ["No", "Yes"])
extra = st.slider("Extra Curricular Score", 0, 10, 5)
communication = st.slider("Communication Skills", 0, 10, 6)
projects = st.slider("Projects Completed", 0, 5, 2)

# Convert input
internship_val = 1 if internship == "Yes" else 0

input_data = [[iq, prev_sem, cgpa, academic,
               internship_val, extra, communication, projects]]

# Prediction
if st.button("Predict Placement"):
    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("✅ Student WILL get Placement")
    else:
        st.error("❌ Student may NOT get Placement")
