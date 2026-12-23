import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="Apurva's Marks Predictor", page_icon="🎓")

st.title("🎓 Apurva's Marks Predictor")
st.write("Abhyas, Attendance aani Subject tak - mi sangte tula kiti marks bhet til!")

# Model load
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Inputs - BHARI wale
subject = st.selectbox("Subject nivad:", ["Maths", "Science", "English", "Marathi"])
hours = st.slider("Kiti tas abhyas kelas?", 0, 10, 5)
attendance = st.slider("Attendance kiti % ahe?", 0, 100, 80)
prev_marks = st.number_input("Magchya veli kiti marks hote?", 0, 100, 60)

if st.button("Predict kara 🚀"):
    # Prediction
    base = model.predict([[hours]])[0]
    final_marks = base + (attendance * 0.05) + (prev_marks * 0.05)
    if final_marks > 100:
        final_marks = 100

    st.success(f"{subject} madhe tula andaje {round(final_marks, 1)} marks bhet til!")

    # Motivation
    if final_marks >= 90:
        st.balloons()
        st.write("🔥 TOPPER! Ekdam bhari!")
    elif final_marks >= 70:
        st.write("👏 Chhan! Thoda ajun abhyas kar, 90+ yenaar!")
    else:
        st.write("💪 Ghabru nako! Roz 2 tas vadhva, marks vadh til!")

    # Graph
    st.write("### 📈 Abhyas vs Marks Graph")
    hours_data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    marks_data = model.predict(hours_data.reshape(-1, 1))
    st.line_chart(marks_data)
