import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Marks Predictor")
st.title("📚 Marks Predictor")
st.write("Predict your marks based on your study habits!")

# Train model inside app - No pkl file needed!
@st.cache_resource
def train_model():
    np.random.seed(42)
    data = {
        'Subject': np.random.choice([0, 1, 2], 200),
        'Study_Hours': np.random.randint(1, 11, 200),
        'Attendance': np.random.randint(40, 101, 200),
        'Previous_Marks': np.random.randint(30, 101, 200),
    }
    df = pd.DataFrame(data)
    df['Marks'] = (df['Study_Hours']*3 + df['Attendance']*0.4 + df['Previous_Marks']*0.3).clip(0, 100)
    X = df[['Subject', 'Study_Hours', 'Attendance', 'Previous_Marks']]
    y = df['Marks']
    model = LinearRegression()
    model.fit(X, y)
    return model

model = train_model()

subject = st.selectbox("Select Subject", ["Maths", "Science", "English"])
subject_map = {"Maths": 0, "Science": 1, "English": 2}
study_hours = st.slider("Study Hours per day", 0, 10, 3)
attendance = st.slider("Attendance %", 0, 100, 75)
prev_marks = st.slider("Previous Marks", 0, 100, 60)

if st.button("Predict Marks"):
    data = [[subject_map[subject], study_hours, attendance, prev_marks]]
    prediction = model.predict(data)[0]
    st.success(f"Predicted Marks: {prediction:.2f} / 100")
    st.progress(int(max(0, min(100, prediction))) / 100)
    if prediction >= 80:
        st.balloons()
        st.write("🔥 Excellent! Keep it up!")
    elif prediction >= 50:
        st.write("👍 Good! Push a little more!")
    else:
        st.write("💪 Don't give up! Study 1 hour extra daily!")

st.caption("This is an educational example, not advice.") 
