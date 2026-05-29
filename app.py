import streamlit as st
import pandas as pd
import pickle as pk

# Load model & scaler
model = pk.load(open('model.pkl','rb'))
scaler = pk.load(open('scaler.pkl','rb'))

# App Title
st.title('🏦 Loan Approval Prediction System')
st.markdown('### Fill in the applicant details below to check loan eligibility')

# Input Section
st.markdown('---')
st.subheader('📋 Applicant Information')

no_of_dep = st.slider('Number of Dependents', 0, 5)
grad = st.selectbox('Education Level', ['Graduated','Not Graduated'])
self_emp = st.selectbox('Employment Status', ['Salaried','Self Employed'])

st.subheader('💰 Financial Details')

Annual_Income = st.slider('Annual Income (₹)', 0, 10000000)
Loan_Amount = st.slider('Requested Loan Amount (₹)', 0, 10000000)
Loan_Dur = st.slider('Loan Duration (Years)', 0, 20)
Cibil = st.slider('CIBIL Score', 0, 1000)
Assets = st.slider('Total Assets Value (₹)', 0, 10000000)

# Encoding
grad_s = 0 if grad == 'Graduated' else 1
emp_s = 1 if self_emp == 'Self Employed' else 0

st.markdown('---')

# Prediction Button
if st.button("🔍 Check Loan Status"):
    
    pred_data = pd.DataFrame([[no_of_dep,grad_s,emp_s,Annual_Income,Loan_Amount,Loan_Dur,Cibil,Assets]],
                             columns=['no_of_dependents','education','self_employed','income_annum','loan_amount','loan_term','cibil_score','Assets'])
    
    pred_data = scaler.transform(pred_data)
    prediction = model.predict(pred_data)

    st.subheader('📊 Prediction Result')

    if prediction[0] == 1:
        st.success('✅ Loan Approved')
        st.info('The applicant meets the eligibility criteria.')
    else:
        st.error('❌ Loan Rejected')
        
        st.warning('The applicant does not meet the eligibility criteria.')






















# import streamlit as st
# import pandas as pd
# import pickle as pk

# model = pk.load(open('model.pkl','rb'))
# scaler = pk.load(open('scaler.pkl','rb'))

# st.header('Loan Predcition App')

# no_of_dep = st.slider('Choose No of dependents', 0, 5)
# grad = st.selectbox('Choose Education',['Graduated','Not Graduated'])
# self_emp = st.selectbox('Self Emoployed ?',['Yes','No'])
# Annual_Income = st.slider('Choose Annual Income', 0, 10000000)
# Loan_Amount = st.slider('Choose Loan Amount', 0, 10000000)
# Loan_Dur = st.slider('Choose Loan Duration', 0, 20)
# Cibil = st.slider('Choose Cibil Score', 0, 1000)
# Assets = st.slider('Choose Assets', 0, 10000000)

# if grad =='Graduated':
#     grad_s =0
# else:
#     grad_s = 1

# if self_emp =='No':
#     emp_s =0
# else:
#     emp_s = 1

# if st.button("Predict"):
#     pred_data = pd.DataFrame([[no_of_dep,grad_s,emp_s,Annual_Income,Loan_Amount,Loan_Dur,Cibil,Assets]],
#                          columns=['no_of_dependents','education','self_employed','income_annum','loan_amount','loan_term','cibil_score','Assets'])
#     pred_data = scaler.transform(pred_data)
#     predict = model.predict(pred_data)
#     if predict[0] == 1:
#         st.markdown('Loan Is Approved')
#     else:
#         st.markdown('Loan Is Rejected')




















# import streamlit as st
# import pandas as pd
# import pickle as pk

# # Page config
# st.set_page_config(page_title="Loan Prediction App", page_icon="💰", layout="wide")

# # ---------------- CUSTOM CSS ----------------
# st.markdown("""
# <style>

# /* General */
# .main {
#     background-color: #0e1117;
# }

# /* Sidebar (Desktop) */
# section[data-testid="stSidebar"] {
#     width: 30% !important;
#     background-color: #111827;
# }

# /* Make sidebar responsive */
# @media (max-width: 768px) {
#     section[data-testid="stSidebar"] {
#         width: 100% !important;
#     }
# }

# /* Buttons */
# .stButton>button {
#     background: linear-gradient(90deg, #4CAF50, #2ecc71);
#     color: white;
#     border-radius: 10px;
#     height: 3em;
#     width: 100%;
#     font-size: 18px;
#     border: none;
# }
# .stButton>button:hover {
#     background: linear-gradient(90deg, #45a049, #27ae60);
# }

# /* Cards */
# .card {
#     padding: 20px;
#     border-radius: 12px;
#     background-color: #1f2937;
#     margin-bottom: 10px;
# }

# /* Result box */
# .result-box {
#     padding: 25px;
#     border-radius: 12px;
#     text-align: center;
#     font-size: 24px;
#     font-weight: bold;
# }

# /* Mobile adjustments */
# @media (max-width: 768px) {

#     h1 {
#         font-size: 26px !important;
#     }

#     .result-box {
#         font-size: 18px;
#         padding: 15px;
#     }

#     .card {
#         padding: 15px;
#         font-size: 14px;
#     }
# }

# </style>
# """, unsafe_allow_html=True)

# # ---------------- LOAD MODEL ----------------
# model = pk.load(open('model.pkl','rb'))
# scaler = pk.load(open('scaler.pkl','rb'))

# # ---------------- TITLE ----------------
# st.markdown("<h1 style='text-align:center;'>💰 Loan Prediction Dashboard</h1>", unsafe_allow_html=True)
# st.markdown("<hr>", unsafe_allow_html=True)

# # ---------------- SIDEBAR ----------------
# st.sidebar.markdown("## 🔧 User Input Panel")

# with st.sidebar.expander("👤 Personal Info", expanded=True):
#     no_of_dep = st.slider('Dependents', 0, 5)

# with st.sidebar.expander("🎓 Education & Work", expanded=True):
#     grad = st.selectbox('Education', ['Graduated','Not Graduated'])
#     self_emp = st.selectbox('Self Employed', ['Yes','No'])

# with st.sidebar.expander("💰 Financial Details", expanded=True):
#     Annual_Income = st.slider('Annual Income (₹)', 0, 10000000, step=50000)
#     Loan_Amount = st.slider('Loan Amount (₹)', 0, 10000000, step=50000)
#     Assets = st.slider('Assets (₹)', 0, 10000000, step=50000)

# with st.sidebar.expander("📊 Credit Details", expanded=True):
#     Loan_Dur = st.slider('Loan Duration (Years)', 0, 20)
#     Cibil = st.slider('CIBIL Score', 0, 1000)

# # Encoding
# grad_s = 0 if grad == 'Graduated' else 1
# emp_s = 1 if self_emp == 'Yes' else 0

# # ---------------- RESPONSIVE LAYOUT ----------------
# # Automatically stack on small screens
# col1, col2 = st.columns(2)

# # Input Summary
# with col1:
#     st.subheader("📋 Applicant Summary")

#     st.markdown(f"""
#     <div class="card">
#     👨‍👩‍👧 Dependents: <b>{no_of_dep}</b><br><br>
#     🎓 Education: <b>{grad}</b><br><br>
#     💼 Employment: <b>{self_emp}</b><br><br>
#     💰 Income: <b>₹{Annual_Income}</b><br><br>
#     🏦 Loan Amount: <b>₹{Loan_Amount}</b><br><br>
#     📅 Duration: <b>{Loan_Dur} years</b><br><br>
#     📊 CIBIL: <b>{Cibil}</b><br><br>
#     🏠 Assets: <b>₹{Assets}</b>
#     </div>
#     """, unsafe_allow_html=True)

# # Prediction
# with col2:
#     st.subheader("🚀 Loan Prediction")

#     if st.button("Predict Loan Status"):
#         pred_data = pd.DataFrame([[no_of_dep,grad_s,emp_s,Annual_Income,
#                                    Loan_Amount,Loan_Dur,Cibil,Assets]],
#                                  columns=['no_of_dependents','education',
#                                           'self_employed','income_annum',
#                                           'loan_amount','loan_term',
#                                           'cibil_score','Assets'])

#         pred_data = scaler.transform(pred_data)
#         predict = model.predict(pred_data)

#         if predict[0] == 1:
#             st.markdown("<div class='result-box' style='background:#1e7e34;color:white;'>✅ Loan Approved</div>", unsafe_allow_html=True)
#             st.balloons()
#         else:
#             st.markdown("<div class='result-box' style='background:#c82333;color:white;'>❌ Loan Rejected</div>", unsafe_allow_html=True)


























# import streamlit as st
# import pandas as pd
# import pickle as pk

# # Page config
# st.set_page_config(page_title="Loan Prediction App", page_icon="💰", layout="wide")

# # Custom CSS (makes it look professional)
# st.markdown("""
#     <style>
#         .main {
#             background-color: #0e1117;
#         }
#         .stButton>button {
#             background-color: #4CAF50;
#             color: white;
#             border-radius: 10px;
#             height: 3em;
#             width: 100%;
#             font-size: 18px;
#         }
#         .stButton>button:hover {
#             background-color: #45a049;
#         }
#         .result-box {
#             padding: 20px;
#             border-radius: 10px;
#             text-align: center;
#             font-size: 22px;
#             font-weight: bold;
#         }
#     </style>
# """, unsafe_allow_html=True)

# # Load model
# model = pk.load(open('model.pkl','rb'))
# scaler = pk.load(open('scaler.pkl','rb'))

# # Title
# st.markdown("<h1 style='text-align:center;'>💰 Loan Prediction App</h1>", unsafe_allow_html=True)
# st.markdown("<hr>", unsafe_allow_html=True)

# # Sidebar for inputs
# st.sidebar.header("🔧 Input Details")

# no_of_dep = st.sidebar.slider('No of Dependents', 0, 5)
# grad = st.sidebar.selectbox('Education', ['Graduated','Not Graduated'])
# self_emp = st.sidebar.selectbox('Self Employed ?', ['Yes','No'])
# Annual_Income = st.sidebar.slider('Annual Income', 0, 10000000, step=50000)
# Loan_Amount = st.sidebar.slider('Loan Amount', 0, 10000000, step=50000)
# Loan_Dur = st.sidebar.slider('Loan Duration (Years)', 0, 20)
# Cibil = st.sidebar.slider('CIBIL Score', 0, 1000)
# Assets = st.sidebar.slider('Total Assets', 0, 10000000, step=50000)

# # Encoding
# grad_s = 0 if grad == 'Graduated' else 1
# emp_s = 1 if self_emp == 'Yes' else 0

# # Main layout (2 columns)
# col1, col2 = st.columns(2)

# with col1:
#     st.subheader("📊 Input Summary")
#     st.write(f"Dependents: {no_of_dep}")
#     st.write(f"Education: {grad}")
#     st.write(f"Self Employed: {self_emp}")
#     st.write(f"Income: ₹{Annual_Income}")
#     st.write(f"Loan: ₹{Loan_Amount}")
#     st.write(f"Duration: {Loan_Dur} years")
#     st.write(f"CIBIL: {Cibil}")
#     st.write(f"Assets: ₹{Assets}")

# with col2:
#     st.subheader("🚀 Prediction")

#     if st.button("Predict Loan Status"):
#         pred_data = pd.DataFrame([[no_of_dep,grad_s,emp_s,Annual_Income,
#                                    Loan_Amount,Loan_Dur,Cibil,Assets]],
#                                  columns=['no_of_dependents','education',
#                                           'self_employed','income_annum',
#                                           'loan_amount','loan_term',
#                                           'cibil_score','Assets'])

#         pred_data = scaler.transform(pred_data)
#         predict = model.predict(pred_data)

#         if predict[0] == 1:
#             st.markdown("<div class='result-box' style='background-color:#1e7e34;color:white;'>✅ Loan Approved</div>", unsafe_allow_html=True)
#             st.balloons()
#         else:
#             st.markdown("<div class='result-box' style='background-color:#c82333;color:white;'>❌ Loan Rejected</div>", unsafe_allow_html=True)



















