import streamlit as st
import pickle

st.set_page_config(page_title="Marks Predictor")
st.title("📚 Marks Predictor")
st.write("Predict your marks based on your study habits!")

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Inputs
subject = st.selectbox("Select Subject", ["Maths", "Science", "English"])
subject_map = {"Maths": 0, "Science": 1, "English": 2}

study_hours = st.slider("Study Hours per day", 0, 10, 3)
attendance = st.slider("Attendance %", 0, 100, 75)
prev_marks = st.slider("Previous Marks", 0, 100, 60)

if st.button("Predict Marks"):
    # SAME ORDER as training: Subject, Study_Hours, Attendance, Previous_Marks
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
