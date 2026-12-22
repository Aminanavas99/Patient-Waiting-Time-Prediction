
# --------------------------------------------------------------------------------------------------



import streamlit as st
import pickle
import pandas as pd

# def main():
#     df = pd.read_csv('Hospital Wait  TIme Data.csv')
#     model = pickle.load(open('waiting_tym_pred.sav', 'rb'))
#     feature_columns = pickle.load(open('feature_columns.sav', 'rb'))
#     age = st.selectbox('Select Age Group', df['AgeGroup'].unique())
#
#     department = st.selectbox('Select Department', df['Department'].unique())
#
#     appointment = st.selectbox('Select Appointment Type', df['AppointmentType'].unique())
#
#     arrival = st.selectbox('Select Arrival Method', df['ArrivalMethod'].unique())
#
#     triage = st.selectbox('Select Triage Category', df['TriageCategory'].unique())
#
#     reason = st.selectbox('Select Reason For Visit', df['ReasonForVisit'].unique())
#
#     consultation = st.selectbox('Consultation Needed', [True, False])
#
#     occupancy = st.number_input('Facility Occupancy Rate')
#
#     providers = st.number_input('Providers On Shift', min_value=0)
#
#     nurses = st.number_input('Nurses On Shift', min_value=0)
#
#     ratio = st.number_input('Staff To Patient Ratio')
#
#     hour = st.number_input('Arrival Hour', min_value=0, max_value=23)
#
#     day = st.selectbox('Arrival Day Of Week', list(range(7)))
#
#     feature = pd.DataFrame([{
#         'AgeGroup': age,
#         'Department': department,
#         'AppointmentType': appointment,
#         'ArrivalMethod': arrival,
#         'TriageCategory': triage,
#         'ReasonForVisit': reason,
#         'ConsultationNeeded': consultation,
#         'FacilityOccupancyRate': occupancy,
#         'ProvidersOnShift': providers,
#         'NursesOnShift': nurses,
#         'StaffToPatientRatio': ratio,
#         'ArrivalHour': hour,
#         'ArrivalDayOfWeek': day
#     }])
#
#     feature = pd.get_dummies(
#         feature,
#         columns=['AgeGroup', 'Department', 'AppointmentType',
#                  'ArrivalMethod', 'TriageCategory', 'ReasonForVisit'],
#         drop_first=True,
#         dtype=int
#     )
#
#     feature = feature.reindex(columns=feature_columns, fill_value=0)
#
#     predict = st.button('Predict Waiting Time')
#
#     if predict:
#         result = model.predict(feature)
#         st.success(f'Predicted Waiting Time: {result[0]:.2f} minutes')
#
# main()

# -----------------------------------------------------------------------------

import pickle

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Hospital Wait Time Predictor", page_icon="🏥", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
/* modern font (icon fonts are left alone) */
.stApp, .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label,
.stApp input, .stApp button, .stApp div[data-baseweb="select"],
[role="listbox"], [role="option"], .result {
    font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif !important;
}
.hero h1 { font-weight: 800; letter-spacing: -0.02em; }
.stApp h3 { font-weight: 700; letter-spacing: -0.01em; }
.stApp label p { font-weight: 600; }
.stApp, header[data-testid="stHeader"] { background: #ffffff; }
.stApp, .stApp h3, .stApp label, .stApp label p { color: #14532d; }
.hero {
    background: #15803d;
    padding: 1.6rem 1.8rem;
    border-radius: 14px;
    margin-bottom: 1.2rem;
}
.hero h1 { color: #ffffff; font-size: 1.8rem; margin: 0; padding: 0; }
.hero p  { color: #ffffff; margin: 0.4rem 0 0 0; }
div[data-testid="stFormSubmitButton"] button {
    width: 100%;
    background: #15803d;
    color: #ffffff;
    border: none;
    border-radius: 10px;
    padding: 0.7rem;
    font-weight: 600;
}
div[data-testid="stFormSubmitButton"] button:hover {
    background: #166534;
    color: #ffffff;
}
.result {
    background: #f0fdf4;
    border-left: 6px solid #15803d;
    border-radius: 10px;
    padding: 1.2rem 1.5rem;
    color: #14532d;
}
.result .value { font-size: 2.4rem; font-weight: 700; }
/* white input fields, even if the dark theme is active */
div[data-baseweb="select"] > div,
div[data-baseweb="input"],
div[data-baseweb="input"] > div,
div[data-baseweb="input"] input,
div[data-testid="stSelectbox"] div[role="group"],
div[data-testid="stNumberInput"] div[data-testid="stNumberInputContainer"],
div[data-testid="stNumberInput"] input,
div[data-testid="stNumberInput"] button {
    background-color: #ffffff !important;
    color: #14532d !important;
    -webkit-text-fill-color: #14532d;
}
div[data-baseweb="select"] > div,
div[data-testid="stSelectbox"] div[role="group"],
div[data-testid="stNumberInputContainer"] { border: 1px solid #15803d !important; }
div[data-baseweb="select"] svg, div[data-testid="stSelectbox"] svg { fill: #15803d; color: #15803d; }
div[data-baseweb="popover"] ul, div[data-baseweb="popover"] li,
[role="listbox"], [role="option"] {
    background-color: #ffffff !important;
    color: #14532d !important;
}
[role="option"]:hover { background-color: #f0fdf4 !important; }
/* gradient button */
div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #15803d, #22c55e) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(21, 128, 61, 0.30);
    transition: transform 0.2s, box-shadow 0.2s, filter 0.2s;
}
div[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(21, 128, 61, 0.45);
    filter: brightness(1.08);
}
/* soft white-to-green page background */
.stApp { background: linear-gradient(135deg, #ffffff 0%, #ecfdf3 45%, #c9f2d7 100%) !important;
         background-attachment: fixed !important; }
header[data-testid="stHeader"] { background: transparent !important; }
/* two separate white cards */
.st-key-patient_card, .st-key-facility_card {
    background: #ffffff;
    border: 1px solid #dcfce7 !important;
    border-radius: 18px !important;
    padding: 1.4rem !important;
    box-shadow: 0 10px 30px rgba(21, 128, 61, 0.12);
    margin-bottom: 0.6rem;
}
/* full-width button */
.st-key-prediction_form div.stElementContainer:has(div[data-testid="stFormSubmitButton"]),
div.stElementContainer:has(div[data-testid="stFormSubmitButton"]),
div[data-testid="stFormSubmitButton"],
div[data-testid="stFormSubmitButton"] button { width: 100% !important; }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    return pd.read_csv('Hospital Wait  TIme Data.csv')


@st.cache_resource
def load_model():
    with open('waiting_tym_pred.sav', 'rb') as f:
        model = pickle.load(f)
    with open('feature_columns.sav', 'rb') as f:
        feature_columns = pickle.load(f)
    return model, feature_columns


def options(df, column):
    return df[column].dropna().unique()


def typical(df, column):
    """Median of a column, used as a sensible starting value."""
    return float(df[column].median()) if column in df.columns else 0.0


def main():
    df = load_data()
    model, feature_columns = load_model()

    st.markdown("""
    <div class="hero">
        <h1>🏥 Hospital Wait Time Predictor</h1>
        <p>Enter the visit details to estimate the patient's waiting time.</p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("prediction_form", border=False):
        with st.container(border=True, key="patient_card"):
            st.subheader("Patient and visit")
            col1, col2 = st.columns(2)
            with col1:
                age = st.selectbox('Age Group', options(df, 'AgeGroup'))
                department = st.selectbox('Department', options(df, 'Department'))
                appointment = st.selectbox('Appointment Type', options(df, 'AppointmentType'))
                consultation = st.selectbox(
                    'Consultation Needed', [True, False],
                    format_func=lambda x: "Yes" if x else "No")
            with col2:
                arrival = st.selectbox('Arrival Method', options(df, 'ArrivalMethod'))
                triage = st.selectbox('Triage Category', options(df, 'TriageCategory'))
                reason = st.selectbox('Reason For Visit', options(df, 'ReasonForVisit'))

        with st.container(border=True, key="facility_card"):
            st.subheader("Facility status")
            col1, col2 = st.columns(2)
            with col1:
                occupancy = st.number_input(
                    'Facility Occupancy Rate', min_value=0.0,
                    value=typical(df, 'FacilityOccupancyRate'))
                providers = st.number_input(
                    'Providers On Shift', min_value=0,
                    value=int(typical(df, 'ProvidersOnShift')))
                nurses = st.number_input(
                    'Nurses On Shift', min_value=0,
                    value=int(typical(df, 'NursesOnShift')))
            with col2:
                ratio = st.number_input(
                    'Staff To Patient Ratio', min_value=0.0,
                    value=typical(df, 'StaffToPatientRatio'))
                hour = st.number_input(
                    'Arrival Hour (0-23)', min_value=0, max_value=23,
                    value=int(typical(df, 'ArrivalHour')))
                day = st.selectbox('Arrival Day Of Week (0-6)', list(range(7)))

        predict = st.form_submit_button('Predict Waiting Time')

    if predict:
        feature = pd.DataFrame([{
            'AgeGroup': age,
            'Department': department,
            'AppointmentType': appointment,
            'ArrivalMethod': arrival,
            'TriageCategory': triage,
            'ReasonForVisit': reason,
            'ConsultationNeeded': consultation,
            'FacilityOccupancyRate': occupancy,
            'ProvidersOnShift': providers,
            'NursesOnShift': nurses,
            'StaffToPatientRatio': ratio,
            'ArrivalHour': hour,
            'ArrivalDayOfWeek': day
        }])

        # No drop_first here: with a single row it would remove every category.
        # reindex() already discards the baseline columns the model doesn't use.
        feature = pd.get_dummies(
            feature,
            columns=['AgeGroup', 'Department', 'AppointmentType',
                     'ArrivalMethod', 'TriageCategory', 'ReasonForVisit'],
            dtype=int
        )
        feature = feature.reindex(columns=feature_columns, fill_value=0)

        result = model.predict(feature)

        st.markdown(f"""
        <div class="result">
            <div>Estimated waiting time</div>
            <div class="value">{result[0]:.0f} minutes</div>
        </div>
        """, unsafe_allow_html=True)

    st.caption("This is a statistical estimate for planning only. "
               "It must not be used to decide triage priority or delay care.")


main()



