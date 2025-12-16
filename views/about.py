import streamlit as st
import os

def show():
    st.title("About This Project")
    
    st.markdown("""
    <div class="dashboard-card animate-fade-in">
        <h3>Final Year Project</h3>
        <p>This Mental Health Analysis website was developed as a Final Year Project to demonstrate the application of Machine Learning and Web Development in healthcare.</p>
        <p><strong>Goal:</strong> To provide an accessible, user-friendly platform for early detection and monitoring of depression symptoms.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.subheader("Methodology")
    st.write("""
    The application uses the **PHQ-9 (Patient Health Questionnaire-9)**, a standard tool used by health care professionals to screen for depression.
    """)
    
    st.markdown("---")
    st.header("📊 Dataset & Model Analysis")
    st.markdown("The following insights were derived from the machine learning analysis of the mental health dataset.")
    
    # Graphs Section
    
    # Row 1
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.markdown("#### Severity Distribution")
        st.image("assets/severity_dist.png", use_column_width=True)
        st.caption("Distribution of depression severity levels in the dataset.")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.markdown("#### Top Features")
        st.image("assets/top_words.png", use_column_width=True)
        st.caption("Most important words/features identified by the model.")
        st.markdown('</div>', unsafe_allow_html=True)

    # Row 2
    col3, col4 = st.columns(2)
    with col3:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.markdown("#### Model Accuracy")
        st.image("assets/train_test_acc.png", use_column_width=True)
        st.caption("Comparison of Training vs Testing Accuracy.")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col4:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.markdown("#### Precision & Recall")
        st.image("assets/precision_recall.png", use_column_width=True)
        st.caption("Precision, Recall, and F1-Score metrics per class.")
        st.markdown('</div>', unsafe_allow_html=True)

    # Row 3
    st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
    st.markdown("#### Model Comparison")
    st.image("assets/model_comparison.png", use_column_width=True)
    st.caption("Performance comparison of different machine learning models.")
    st.markdown('</div>', unsafe_allow_html=True)
