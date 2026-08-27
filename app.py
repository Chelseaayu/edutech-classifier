import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="Jaya Jaya Institut Prediction", layout="wide", initial_sidebar_state="expanded")

# Load data and models
@st.cache_data
def load_data():
    df = pd.read_csv('data.csv', sep=';')
    return df

@st.cache_resource
def load_models():
    model = joblib.load('model/model.joblib')
    scaler = joblib.load('model/scaler.joblib')
    le = joblib.load('model/label_encoder.joblib')
    return model, scaler, le

df = load_data()
try:
    model, scaler, le = load_models()
    model_loaded = True
except:
    model_loaded = False

st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3135/3135810.png", width=100)
st.sidebar.title("Jaya Jaya Institut")
st.sidebar.info("Gunakan Looker Studio untuk mengakses Dashboard Utama. Halaman ini didedikasikan untuk Prototype Machine Learning.")

st.title("🔮 Student Dropout Prediction Prototype")
st.write("Enter student details to predict their likelihood of dropping out and understand the key risk factors.")
st.markdown("---")

if not model_loaded:
    st.error("Model not found. Please train the model first by running notebook.ipynb.")
else:
    st.sidebar.header("Student Data Input")
    
    # Default all features to median
    input_data = {}
    for col in df.columns:
        if col != 'Status' and col != 'Status_encoded':
            input_data[col] = df[col].median()
            
    # Interactive inputs for the most important features
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Financial & Demographics")
        input_data['Tuition_fees_up_to_date'] = st.selectbox("Tuition fees up to date? (1=Yes, 0=No)", [1, 0])
        input_data['Scholarship_holder'] = st.selectbox("Scholarship holder? (1=Yes, 0=No)", [0, 1])
        input_data['Age_at_enrollment'] = st.number_input("Age at Enrollment", min_value=15, max_value=80, value=int(input_data['Age_at_enrollment']))
        input_data['Debtor'] = st.selectbox("Is Debtor? (1=Yes, 0=No)", [0, 1])
        
    with col2:
        st.markdown("#### Academic Performance")
        input_data['Curricular_units_1st_sem_approved'] = st.number_input("1st Sem Units Approved", value=int(input_data['Curricular_units_1st_sem_approved']))
        input_data['Curricular_units_2nd_sem_approved'] = st.number_input("2nd Sem Units Approved", value=int(input_data['Curricular_units_2nd_sem_approved']))
        input_data['Curricular_units_1st_sem_grade'] = st.slider("1st Sem Grade Average", 0.0, 20.0, float(input_data['Curricular_units_1st_sem_grade']))
        input_data['Curricular_units_2nd_sem_grade'] = st.slider("2nd Sem Grade Average", 0.0, 20.0, float(input_data['Curricular_units_2nd_sem_grade']))

    st.markdown("---")
    if st.button("Predict Student Status", type="primary"):
        input_df = pd.DataFrame([input_data])
        # Ensure column order matches training data
        input_df = input_df[scaler.feature_names_in_] if hasattr(scaler, 'feature_names_in_') else input_df
        input_scaled = scaler.transform(input_df)
        prediction = model.predict(input_scaled)
        prediction_label = le.inverse_transform(prediction)[0]
        
        # Predict probabilities if supported
        probabilities = model.predict_proba(input_scaled)[0]
        dropout_prob = probabilities[list(le.classes_).index('Dropout')] * 100
        
        # 4. Interpretability (Explanations)
        st.subheader("Prediction Result")
        if prediction_label == 'Dropout':
            st.error(f"⚠️ **Prediction: {prediction_label}** (Probability: {dropout_prob:.1f}%)")
            st.write("**Analysis & Key Risk Factors:**")
            if input_data['Tuition_fees_up_to_date'] == 0:
                st.write("- 🔴 **Unpaid Tuition Fees:** This is one of the strongest indicators of dropout risk. Immediate financial consultation is recommended.")
            if input_data['Curricular_units_1st_sem_grade'] < 10:
                st.write("- 🔴 **Low 1st Semester Grades:** The student is struggling academically early on. Remedial classes or tutoring should be offered.")
            if input_data['Debtor'] == 1:
                st.write("- 🔴 **Debt Issues:** The student has outstanding debts which adds financial pressure.")
        elif prediction_label == 'Graduate':
            st.success(f"✅ **Prediction: {prediction_label}**")
            st.write("This student is on a solid academic path and exhibits low risk of dropping out.")
