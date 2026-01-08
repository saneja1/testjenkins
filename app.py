import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Beautiful Streamlit App",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark theme styling
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    }
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    }
    .big-font {
        font-size: 60px !important;
        font-weight: bold;
        color: #00d9ff;
        text-align: center;
        padding: 50px;
        text-shadow: 2px 2px 8px rgba(0, 217, 255, 0.5);
        animation: fadeIn 2s;
    }
    .subtitle {
        font-size: 24px;
        color: #a8dadc;
        text-align: center;
        margin-top: -30px;
        animation: fadeIn 3s;
    }
    .card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 40px;
        margin: 20px auto;
        max-width: 800px;
        box-shadow: 0 8px 32px 0 rgba(0, 217, 255, 0.2);
        border: 1px solid rgba(0, 217, 255, 0.3);
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .emoji-container {
        text-align: center;
        font-size: 80px;
        animation: bounce 2s infinite;
    }
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-20px); }
    }
    </style>
    """, unsafe_allow_html=True)

# Main content
st.markdown('<div class="card">', unsafe_allow_html=True)

st.markdown('<div class="emoji-container">👋</div>', unsafe_allow_html=True)

st.markdown('<p class="big-font">Hello How Are You</p>', unsafe_allow_html=True)

st.markdown('<p class="subtitle">Welcome to this beautiful Streamlit application!</p>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Additional decorative elements
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div style='text-align: center; padding: 20px; background: rgba(255,255,255,0.1); border-radius: 15px; margin: 10px;'>
            <h3 style='color: white;'>🎨</h3>
            <p style='color: white;'>Beautiful Design</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div style='text-align: center; padding: 20px; background: rgba(255,255,255,0.1); border-radius: 15px; margin: 10px;'>
            <h3 style='color: white;'>⚡</h3>
            <p style='color: white;'>Fast & Responsive</p>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div style='text-align: center; padding: 20px; background: rgba(255,255,255,0.1); border-radius: 15px; margin: 10px;'>
            <h3 style='color: white;'>✨</h3>
            <p style='color: white;'>Modern UI</p>
        </div>
    """, unsafe_allow_html=True)
