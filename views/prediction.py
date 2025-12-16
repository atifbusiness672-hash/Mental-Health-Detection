import streamlit as st
import views.history as history

def calculate_phq9_score(answers):
    mapping = {
        "Not at all": 0,
        "Several days": 1,
        "More than half the days": 2,
        "Nearly every day": 3
    }
    return sum([mapping[ans] for ans in answers])

def get_severity(score):
    if score <= 4: return "Minimal"
    elif score <= 9: return "Mild"
    elif score <= 14: return "Moderate"
    elif score <= 19: return "Moderately Severe"
    else: return "Severe"

def show():
    st.title("Depression Assessment (PHQ-9)")
    
    st.markdown("""
    <div class="dashboard-card animate-fade-in">
        <h3 style="margin-bottom: 0.5rem;">Patient Health Questionnaire (PHQ-9)</h3>
        <p style="color: #64748b;">Over the last 2 weeks, how often have you been bothered by any of the following problems?</p>
    </div>
    """, unsafe_allow_html=True)
    
    questions = [
        "1. Little interest or pleasure in doing things",
        "2. Feeling down, depressed, or hopeless",
        "3. Trouble falling or staying asleep, or sleeping too much",
        "4. Feeling tired or having little energy",
        "5. Poor appetite or overeating",
        "6. Feeling bad about yourself — or that you are a failure or have let yourself or your family down",
        "7. Trouble concentrating on things, such as reading the newspaper or watching television",
        "8. Moving or speaking so slowly that other people could have noticed? Or the opposite — being so fidgety or restless that you have been moving around a lot more than usual",
        "9. Thoughts that you would be better off dead or of hurting yourself in some way"
    ]
    
    options = ["Not at all", "Several days", "More than half the days", "Nearly every day"]
    answers = []
    
    with st.form("prediction_form"):
        for i, q in enumerate(questions):
            st.markdown(f"""
            <div style="background: white; padding: 1.5rem; border-radius: 12px; margin-bottom: 1rem; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
                <h4 style="margin-bottom: 1rem; font-size: 1.1rem;">{q}</h4>
            </div>
            """, unsafe_allow_html=True)
            
            # Use columns for options to make it look like a scale
            ans = st.radio(f"Select answer for question {i+1}", options, horizontal=True, label_visibility="collapsed", key=f"q{i}")
            answers.append(ans)
            st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
        submitted = st.form_submit_button("Analyze Results", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
        if submitted:
            score = calculate_phq9_score(answers)
            severity = get_severity(score)
            
            # Save result
            history.save_result(st.session_state.username, score, severity)
            
            st.markdown("---")
            
            # Result Card
            color_map = {
                "Minimal": "#10b981", # Green
                "Mild": "#3b82f6",    # Blue
                "Moderate": "#f59e0b", # Yellow/Orange
                "Moderately Severe": "#f97316", # Orange
                "Severe": "#ef4444"   # Red
            }
            color = color_map.get(severity, "#64748b")
            
            st.markdown(f"""
            <div class="dashboard-card animate-fade-in" style="border-left: 8px solid {color}; text-align: center; padding: 3rem;">
                <h2 style="color: {color}; font-size: 2.5rem; margin-bottom: 0.5rem;">{severity} Depression</h2>
                <h3 style="color: #64748b; font-size: 1.5rem;">Score: {score} / 27</h3>
                <div style="margin-top: 1.5rem; background: #e2e8f0; height: 10px; border-radius: 5px; overflow: hidden;">
                    <div style="background: {color}; width: {(score/27)*100}%; height: 100%;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if severity != "Minimal":
                st.info("Based on your results, we recommend visiting the **Treatments** page or consulting a healthcare professional.")
