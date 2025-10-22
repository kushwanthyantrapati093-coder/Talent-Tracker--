import streamlit as st

def apply_css():
    st.markdown("""
    <style>
    .job-card {
        padding: 15px;
        border-radius: 12px;
        background: linear-gradient(90deg, #f3f3f3, #e0e0e0);
        margin-bottom: 15px;
        transition: transform 0.2s;
    }
    .job-card:hover {
        transform: scale(1.02);
        background: linear-gradient(90deg, #e0e0e0, #f3f3f3);
    }
    .apply-btn {
        background: linear-gradient(to right, #4CAF50, #81C784);
        border: none;
        color: white;
        padding: 10px 20px;
        text-align: center;
        text-decoration: none;
        font-size: 14px;
        border-radius: 8px;
        cursor: pointer;
        transition: 0.3s;
    }
    .apply-btn:hover {
        transform: scale(1.05);
        box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
    }
    </style>
    """, unsafe_allow_html=True)
