import streamlit as st
import pandas as pd
import os

HISTORY_FILE = 'history.csv'

def init_history_db():
    if not os.path.exists(HISTORY_FILE):
        df = pd.DataFrame(columns=['username', 'date', 'score', 'severity'])
        df.to_csv(HISTORY_FILE, index=False)

def get_user_history(username):
    init_history_db()
    df = pd.read_csv(HISTORY_FILE)
    return df[df['username'] == username]

def save_result(username, score, severity):
    init_history_db()
    df = pd.read_csv(HISTORY_FILE)
    new_entry = pd.DataFrame({
        'username': [username],
        'date': [pd.Timestamp.now().strftime("%Y-%m-%d %H:%M")],
        'score': [score],
        'severity': [severity]
    })
    df = pd.concat([df, new_entry], ignore_index=True)
    df.to_csv(HISTORY_FILE, index=False)

def show():
    st.title("Your Assessment History")
    
    username = st.session_state.username
    history_df = get_user_history(username)
    
    if history_df.empty:
        st.info("No assessment history found. Go to the Prediction page to take your first test.")
    else:
        st.markdown(f"### Past Results for {username}")
        
        # Display as a table
        st.dataframe(
            history_df[['date', 'score', 'severity']].sort_values(by='date', ascending=False),
            use_container_width=True,
            hide_index=True
        )
        
        # Simple chart
        st.line_chart(history_df.set_index('date')['score'])
