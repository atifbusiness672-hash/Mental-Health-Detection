import streamlit as st

def show():
    st.title("Welcome to Mental Health Analysis")
    
    st.markdown("""
    <div class="dashboard-card">
        <h3>Your Mental Health Matters</h3>
        <p>This application is designed to help you monitor your mental well-being using advanced analysis and standard psychological assessments.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="dashboard-card">
            <h4>🎯 Prediction</h4>
            <p>Take our assessment to understand your current mental state based on the PHQ-9 scale.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="dashboard-card">
            <h4>📚 Resources</h4>
            <p>Access valuable information about prevention, treatments, and mental health history.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.image("https://images.unsplash.com/photo-1493836512294-502baa1986e2?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80", caption="Mental Health Awareness", use_container_width=True)
