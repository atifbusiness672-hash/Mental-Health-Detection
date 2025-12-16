import streamlit as st
import pandas as pd
import auth
import os

def show():
    st.title("Admin Panel 🛡️")
    
    st.markdown("""
    <div class="dashboard-card animate-fade-in">
        <h3>System Overview</h3>
        <p>Manage users and view system-wide prediction data.</p>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["👥 Registered Users", "📊 Prediction History"])
    
    with tab1:
        if os.path.exists(auth.USER_DB_FILE):
            df_users = pd.read_csv(auth.USER_DB_FILE)
            # Hide password column
            if 'password' in df_users.columns:
                df_users = df_users.drop(columns=['password'])
            
            st.dataframe(df_users, use_container_width=True)
            st.caption(f"Total Users: {len(df_users)}")
        else:
            st.warning("No user database found.")
            
    with tab2:
        history_file = 'history.csv'
        if os.path.exists(history_file):
            df_history = pd.read_csv(history_file)
            st.dataframe(df_history, use_container_width=True)
            
            # Download button
            csv = df_history.to_csv(index=False).encode('utf-8')
            st.download_button(
                "Download History CSV",
                csv,
                "prediction_history.csv",
                "text/csv",
                key='download-csv'
            )
            
            st.caption(f"Total Predictions: {len(df_history)}")
        else:
            st.info("No prediction history available yet.")
