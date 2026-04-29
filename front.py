import streamlit as st
import requests

api_url = 'http://127.0.0.1:9021/predict'

st.title('Bank Project')

person_age = st.number_input('возраст', min_value=0, max_value=100, step=5)
person_gender = st.selectbox('пол', ['male', 'female'])
person_education = st.selectbox('образование', ['Associate','Bachelor', 'Doctorate', 'High School', 'Master'])
person_income = st.number_input('доход', min_value=0, step=500)
person_emp_exp = st.number_input('опыт', min_value=0, step=1)
person_home_ownership = st.selectbox('владение', ['OTHER', 'OWN', 'RENT', 'MORTGAGE'])
loan_amnt = st.number_input('кредит', min_value=0, step=500)
loan_intent = st.selectbox('кредит намерение', ['EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE', 'DEBTCONSOLIDATION'])
loan_int_rate = st.number_input('ставка по кредиту', min_value=0.0)
loan_percent_income = st.number_input('процентный доход по кредиту', min_value=0.0)
cb_person_cred_hist_length = st.number_input('кредитная история', min_value=0.0)
credit_score = st.number_input('кредитный рейтинг', min_value=0.0)
previous_loan_defaults_on_file = st.selectbox('прошлый кредить',['Yes', 'No'])


bank_data = {
    'person_age': person_age,
    'person_gender': person_gender,
    'person_education': person_education,
    'person_income': person_income,
    'person_emp_exp': person_emp_exp,
    'person_home_ownership': person_home_ownership,
    'loan_amnt': loan_amnt,
    'loan_intent': loan_intent,
    'loan_int_rate': loan_int_rate,
    'loan_percent_income': loan_percent_income,
    'cb_person_cred_hist_length': cb_person_cred_hist_length,
    'credit_score': credit_score,
    'previous_loan_defaults_on_file': previous_loan_defaults_on_file,

}

if st.button('Predict'):
    try:
        answer = requests.post(api_url, json=bank_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f"Result: {result.get('Predict')}")
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error('Ошибка подключения к API')


