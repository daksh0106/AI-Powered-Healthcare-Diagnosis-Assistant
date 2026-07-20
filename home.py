import streamlit as st

st.set_page_config(
    page_title="18x Health",
    page_icon="🩺",
    layout="wide"
)

# Hero Styling
st.markdown("""
    <style>
    .hero-container {
        text-align: center;
        padding: 40px 20px;
        background: linear-gradient(135deg, #1e293b, #0f172a);
        border-radius: 16px;
        color: white;
        margin-bottom: 30px;
    }
    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        margin-bottom: 10px;
    }
    .hero-subtitle {
        font-size: 1.4rem;
        color: #94a3b8;
        margin-bottom: 15px;
    }
    .hero-text {
        font-size: 1.1rem;
        color: #cbd5e1;
    }
    </style>
    
    <div class="hero-container">
        <div class="hero-title">Welcome to 18x Health 🩺</div>
        <div class="hero-subtitle">Your AI-Powered Clinical Diagnostic Assistant</div>
        <div class="hero-text">Empowering your health journey with real-time, professional analysis.</div>
    </div>
""", unsafe_allow_html=True)

# Action Callout
c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    if st.button("🚀 Start Your Consultation Now", use_container_width=True, type="primary"):
        st.switch_page("app.py")

st.markdown("---")

# Founder Section
col_avatar, col_bio = st.columns([1, 3])

with col_avatar:
    st.image("https://ui-avatars.com/api/?name=Daksh+Tiwari&size=200&background=0D8ABC&color=fff", width=180)

with col_bio:
    st.subheader("Message from the Founder")
    st.markdown("**Daksh Tiwari** — *Creator of 18x Health*")
    st.write(
        "I built 18x Health to bridge the gap between initial symptom awareness "
        "and clinical action, empowering individuals with accessible, AI-driven guidance."
    )
