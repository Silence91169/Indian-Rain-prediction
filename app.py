import html

import streamlit as st
import pandas as pd
import joblib
import sys
import os

# Add current directory to path to import utils
sys.path.append(os.getcwd())
try:
    from utils.weather_api import get_current_weather
except ImportError:
    st.error("Error importing modules. Please run from root.")
    st.stop()

# Page Config
st.set_page_config(
    page_title="Weather Predict",
    page_icon="⛈️",
    layout="centered"
)

# DARK SCIENTIFIC UI - CSS
st.markdown("""
    <style>
    /* 1. Global Reset & Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .stApp {
        background-color: #0F172A; /* Slate 900 - Deep Dark Blue/Grey */
        font-family: 'Inter', sans-serif;
    }
    
    /* 2. Text Colors */
    h1 {
        color: #F8FAFC !important; /* White */
        font-weight: 800;
        font-size: 3rem;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    p, label {
        color: #94A3B8 !important; /* Slate 400 - Muted Gray */
    }
    
    /* 3. Cards */
    .metric-card {
        background-color: #1E293B; /* Slate 800 */
        border: 1px solid #334155; /* Slate 700 */
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
        text-align: center;
        transition: transform 0.2s;
    }
    .metric-card:hover {
        transform: translateY(-2px);
    }
    .metric-value {
        font-size: 32px;
        font-weight: 700;
        color: #F8FAFC; /* White */
        margin: 8px 0;
    }
    .metric-label {
        font-size: 13px;
        font-weight: 600;
        color: #64748B; /* Slate 500 */
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* 4. Input Elements */
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 1px solid #334155;
        background-color: #1E293B;
        color: #F8FAFC;
        padding: 16px;
        font-family: 'Inter', sans-serif;
    }
    .stTextInput > div > div > input:focus {
        border-color: #3B82F6; /* Blue 500 */
        box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
    }
    
    /* 5. Primary Button */
    .stButton > button {
        background-color: #3B82F6; /* Blue 500 */
        color: white;
        border-radius: 12px;
        border: none;
        padding: 16px 24px;
        font-weight: 600;
        font-family: 'Inter', sans-serif;
        width: 100%;
        box-shadow: 0 10px 15px -3px rgba(59, 130, 246, 0.3);
        transition: all 0.2s;
    }
    .stButton > button:hover {
        background-color: #2563EB; /* Blue 600 */
        transform: translateY(-2px);
        box-shadow: 0 20px 25px -5px rgba(59, 130, 246, 0.4);
    }
    
    /* 6. Result Card */
    .result-container {
        border-radius: 20px;
        padding: 40px;
        margin-top: 32px;
        text-align: center;
        background-color: #1E293B;
        border: 1px solid #334155;
    }
    
    /* Status Colors */
    .status-success {
        border-left: 6px solid #22C55E; /* Green 500 */
        background: linear-gradient(90deg, #1E293B 0%, #14532D 100%);
    }
    .status-success .status-icon { color: #22C55E; }
    .status-success .status-text { color: #F0FDF4; }
    
    .status-neutral {
        border-left: 6px solid #94A3B8;
        background-color: #1E293B;
    }
    .status-neutral .status-icon { color: #94A3B8; }
    .status-neutral .status-text { color: #F8FAFC; }
    
    /* ML Badge */
    .ml-badge {
        display: inline-block;
        padding: 6px 16px;
        background-color: #0F172A;
        color: #3B82F6;
        border: 1px solid #1E293B;
        border-radius: 100px;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.5px;
        margin-bottom: 24px;
    }

    /* Hide Streamlit Chrome */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("<h1>Weather Predict</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; margin-bottom: 40px; font-size: 1.1rem;'>Scientific Rain Forecast System • ML Powered</p>", unsafe_allow_html=True)

# INPUT SECTION
col_main = st.container()

with col_main:
    # Centered Input
    col_spacer1, col_inp, col_spacer2 = st.columns([1, 6, 1])
    
    with col_inp:
        city_name = st.text_input("", placeholder="🔍 Search City (e.g., Mumbai, Delhi)", label_visibility="collapsed")
        st.markdown("<div style='height: 10px'></div>", unsafe_allow_html=True)
        predict_btn = st.button("Generate Prediction")

# LOGIC & DISPLAY
if predict_btn and city_name:
    with st.spinner("Acquiring Satellite & Ground Data..."):
        weather_data, error = get_current_weather(city_name)
        
        if error:
            st.error(f"Error: {error}")
        else:
            try:
                model = joblib.load('models/model_city.pkl')
            except (OSError, EOFError):
                st.error("Model artifact missing.")
                st.stop()
                
            temp = weather_data['temperature']
            humidity = weather_data['humidity']
            city_proper = html.escape(str(weather_data['city']))
            
            # Predict
            input_features = pd.DataFrame([[temp, humidity]], columns=['Temperature', 'Humidity'])
            prediction = model.predict(input_features)[0]
            prob = model.predict_proba(input_features)[0][1]
            
            st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)
            
            # 1. METRICS ROW
            st.markdown(f"<h3 style='color: #F8FAFC; text-align: center; margin-bottom: 20px;'>Live Analysis: {city_proper}</h3>", unsafe_allow_html=True)
            
            m_col1, m_col2 = st.columns(2)
            with m_col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Temperature</div>
                    <div class="metric-value">{temp}°C</div>
                </div>
                """, unsafe_allow_html=True)
                
            with m_col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Humidity</div>
                    <div class="metric-value">{humidity}%</div>
                </div>
                """, unsafe_allow_html=True)
            
            # 2. RESULT CARD
            confidence = prob * 100 if prediction == 1 else (1-prob) * 100
            
            if prediction == 1:
                # RAIN LIKELY
                st.markdown(f"""
                <div class="result-container status-success">
                    <div class="ml-badge">LOGISTIC REGRESSION MODEL</div><br>
                    <div class="status-icon" style="font-size: 56px; margin-bottom: 16px;">🌧️</div>
                    <h2 class="status-text" style="font-size: 28px; margin: 0;">Rain Likely</h2>
                    <p style="color: #BBF7D0; margin-top: 8px;">high precipitation probability calculated</p>
                    <div style="margin-top: 24px; font-weight: 600; color: #F0FDF4;">
                        Model probability: <span style="font-size: 20px;">{confidence:.1f}%</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                # NO RAIN
                st.markdown(f"""
                <div class="result-container status-neutral">
                    <div class="ml-badge">LOGISTIC REGRESSION MODEL</div><br>
                    <div class="status-icon" style="font-size: 56px; margin-bottom: 16px;">☀️</div>
                    <h2 class="status-text" style="font-size: 28px; margin: 0;">Conditions Clear</h2>
                    <p style="color: #94A3B8; margin-top: 8px;">precipitation unlikely currently</p>
                    <div style="margin-top: 24px; font-weight: 600; color: #E2E8F0;">
                        Model probability: <span style="font-size: 20px;">{confidence:.1f}%</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

# Footer
st.markdown("<div style='text-align: center; margin-top: 80px; color: #475569; font-size: 13px;'>System v2.1 • Built for India 🇮🇳</div>", unsafe_allow_html=True)