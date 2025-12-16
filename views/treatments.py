import streamlit as st

def show():
    st.title("Treatment Options")
    
    st.warning("Disclaimer: This information is for educational purposes only. Always consult a healthcare professional for medical advice.")
    
    st.markdown("### Common Treatments for Depression")
    
    tab1, tab2, tab3 = st.tabs(["Therapy", "Medication", "Lifestyle"])
    
    with tab1:
        st.markdown("""
        #### Psychotherapy
        - **CBT (Cognitive Behavioral Therapy):** Helps identify and change negative thought patterns.
        - **IPT (Interpersonal Therapy):** Focuses on improving relationships and social functioning.
        - **Psychodynamic Therapy:** Explores unconscious patterns and past experiences.
        """)
        
    with tab2:
        st.markdown("""
        #### Medication
        - **Antidepressants:** SSRIs, SNRIs, and other classes of medication can help regulate brain chemistry.
        - **Consultation:** Medication should always be prescribed and monitored by a psychiatrist or doctor.
        """)
        
    with tab3:
        st.markdown("""
        #### Lifestyle Changes
        - **Routine:** Establishing a daily routine can provide structure.
        - **Goal Setting:** Setting small, achievable goals can build confidence.
        - **Avoid Alcohol/Drugs:** Substances can worsen depression symptoms.
        """)
