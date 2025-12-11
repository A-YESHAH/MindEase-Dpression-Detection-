import streamlit as st
import pandas as pd
import joblib

model = joblib.load("depression_model.pkl")

st.set_page_config(page_title="Depression Predictor", layout="wide")

if "show_result" not in st.session_state:
    st.session_state.show_result = False
if "prediction" not in st.session_state:
    st.session_state.prediction = None

def sleep_feedback(hours):
    if hours < 6:
        return "You may be getting less sleep than recommended. Increasing sleep duration could be beneficial."
    elif 6 <= hours <= 9:
        return "Your sleep duration is within a healthy recommended range."
    else:
        return "You are sleeping more than the typical recommended range. A small reduction may help."

def predict_depression():
    is_student_val = 1 if st.session_state.is_student == "Yes" else 0
    suicidal_val = 1 if st.session_state.suicidal_thoughts == "Yes" else 0

    input_data = pd.DataFrame([{
        "Age": st.session_state.age,
        "Overall_Pressure": st.session_state.overall_pressure,
        "Is_Student": is_student_val,
        "Study Satisfaction": st.session_state.study_satisfaction,
        "Job Satisfaction": st.session_state.job_satisfaction,
        "Work/Study Hours": st.session_state.work_study_hours,
        "Financial Stress": st.session_state.financial_stress,
        "Suicidal_Thoughts": suicidal_val,
        "Sleep Duration": st.session_state.sleep_duration
    }])

    st.session_state.prediction = model.predict(input_data)[0]
    st.session_state.show_result = True

def reset_form():
    st.session_state.show_result = False
    st.session_state.prediction = None

if not st.session_state.show_result:

    st.markdown(
        """
        <h1 style='text-align:center; font-weight:700;'>
            🧠 Depression Prediction App
        </h1>
        <p style='text-align:center; margin-top:-10px;'>
            Provide the details below to estimate the likelihood of depression risk.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    c1, c2, c3 = st.columns(3)


    with c1:
        st.number_input("Age", min_value=10, max_value=80, value=20, key="age")
        st.selectbox("Are you a student?", ["Yes", "No"], key="is_student")
        st.slider("Overall Pressure (1–10)", 1, 10, 5, key="overall_pressure")

    with c2:
        st.slider("Work/Study Hours (0–16)", 0, 16, 6, key="work_study_hours")
        st.slider("Financial Stress (1–10)", 1, 10, 5, key="financial_stress")
        st.slider("Study Satisfaction (1–10)", 1, 10, 5, key="study_satisfaction")

    with c3:
        st.radio("Ever experienced suicidal thoughts?", ["No", "Yes"], key="suicidal_thoughts")
        st.number_input("Sleep Duration (hours)", 1.0, 12.0, 7.0, key="sleep_duration")
        st.slider("Job Satisfaction (1–10)", 1, 10, 5, key="job_satisfaction")

    st.markdown("---")

    center = st.columns([1, 1, 1])
    with center[1]:
        st.button("Predict", type="primary", on_click=predict_depression)

else:
    st.markdown(
        """
        <h1 style='text-align:center; font-weight:700;'>
            Prediction Result
        </h1>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    if st.session_state.prediction == 1:
        st.error("The model predicts: **At Risk of Depression**")
    else:
        st.success("The model predicts: **No Significant Depression Risk**")

    st.markdown("### Sleep Feedback")
    st.info(sleep_feedback(st.session_state.sleep_duration))

    st.markdown("---")

    center2 = st.columns([1, 1, 1])
    with center2[1]:
        st.button("Predict Again", type="primary", on_click=reset_form)
