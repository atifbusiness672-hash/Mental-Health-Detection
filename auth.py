import streamlit as st
import pandas as pd
import hashlib
import os
from datetime import datetime

USER_DB_FILE = "users.csv"


# ------------------------------
# PASSWORD HASHING
# ------------------------------
def hash_password(password):
    """Hash a password for storing."""
    return hashlib.sha256(password.encode()).hexdigest()


# ------------------------------
# SESSION STATE CONTROL
# ------------------------------
def check_auth():
    """Initialize authentication state."""
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'role' not in st.session_state:
        st.session_state.role = None
    if 'show_register' not in st.session_state:
        st.session_state.show_register = False


# ------------------------------
# USER DATABASE CREATION
# ------------------------------
def create_user_db():
    """Create user database if it doesn't exist."""
    if not os.path.exists(USER_DB_FILE):
        df = pd.DataFrame(columns=['username', 'email', 'password', 'role', 'created_at'])
        df.to_csv(USER_DB_FILE, index=False)


# ------------------------------
# AUTO-SET DEFAULT ADMIN
# ------------------------------
def ensure_admin_exists():
    """Ensure at least one admin exists. If 'atif' exists, make them admin."""
    if os.path.exists(USER_DB_FILE):
        df = pd.read_csv(USER_DB_FILE)

        # If an admin already exists → OK
        if "admin" in df["role"].values:
            return

        # If 'atif' exists (case-insensitive) → make admin
        atif_users = df[df["username"].str.lower() == "atif"]
        if not atif_users.empty:
            df.loc[df["username"].str.lower() == "atif", "role"] = "admin"
            df.to_csv(USER_DB_FILE, index=False)
            return


# ------------------------------
# REGISTRATION
# ------------------------------
def register_user(username, email, password, role='user'):
    """Register a new user."""
    create_user_db()

    try:
        df = pd.read_csv(USER_DB_FILE)
    except:
        df = pd.DataFrame(columns=['username', 'email', 'password', 'role', 'created_at'])

    # Check username (case-insensitive)
    if username.lower() in df['username'].str.lower().values:
        return False, "Username already exists"

    # Check email
    if email in df['email'].values:
        return False, "Email already registered"

    # If username is 'atif' (case-insensitive), automatically make them admin
    if username.lower() == 'atif':
        role = 'admin'

    new_user = pd.DataFrame({
        'username': [username],
        'email': [email],
        'password': [hash_password(password)],
        'role': [role],
        'created_at': [datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
    })

    df = pd.concat([df, new_user], ignore_index=True)
    df.to_csv(USER_DB_FILE, index=False)

    ensure_admin_exists()

    return True, "Registration successful! Please login."


# ------------------------------
# LOGIN
# ------------------------------
def login_user(username, password):
    """Authenticate a user."""
    if not os.path.exists(USER_DB_FILE):
        return False

    try:
        df = pd.read_csv(USER_DB_FILE)
    except:
        return False

    # Check if credentials match
    user = df[(df['username'] == username) &
              (df['password'] == hash_password(password))]

    if not user.empty:
        return True
    return False


# ------------------------------
# GET USER ROLE
# ------------------------------
def get_user_role(username):
    """Get the role of a user."""
    if not os.path.exists(USER_DB_FILE):
        return None

    try:
        df = pd.read_csv(USER_DB_FILE)
        user = df[df['username'] == username]
        if not user.empty:
            return user.iloc[0]['role']
    except:
        return None

    return None


# ------------------------------
# LOGOUT
# ------------------------------
def logout():
    """Logout current user."""
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.role = None
    st.session_state.show_register = False
    st.rerun()


# ------------------------------
# ADMIN PANEL FUNCTIONS
# ------------------------------
def get_all_users():
    """Get all users (admin only)."""
    if not os.path.exists(USER_DB_FILE):
        return pd.DataFrame()

    try:
        df = pd.read_csv(USER_DB_FILE)
        return df[['username', 'email', 'role', 'created_at']]
    except:
        return pd.DataFrame()


def update_user_role(username, new_role):
    """Update a user's role."""
    if not os.path.exists(USER_DB_FILE):
        return False

    try:
        df = pd.read_csv(USER_DB_FILE)
        df.loc[df['username'] == username, 'role'] = new_role
        df.to_csv(USER_DB_FILE, index=False)
        return True
    except:
        return False


def delete_user(username):
    """Delete a user."""
    if not os.path.exists(USER_DB_FILE):
        return False

    try:
        df = pd.read_csv(USER_DB_FILE)
        df = df[df['username'] != username]
        df.to_csv(USER_DB_FILE, index=False)
        ensure_admin_exists()
        return True
    except:
        return False


# ------------------------------
# FIX EXISTING DATABASE
# ------------------------------
def fix_atif_admin():
    """One-time function to fix existing database and make 'Atif' admin."""
    if not os.path.exists(USER_DB_FILE):
        return
    
    try:
        df = pd.read_csv(USER_DB_FILE)
        
        # Find all 'Atif' entries (case-insensitive)
        atif_mask = df['username'].str.lower() == 'atif'
        
        if atif_mask.any():
            # Make the first 'Atif' entry admin
            first_atif_index = df[atif_mask].index[0]
            df.loc[first_atif_index, 'role'] = 'admin'
            
            # Remove duplicate Atif entries (keep only the first one)
            df = df.drop_duplicates(subset=['username'], keep='first')
            
            df.to_csv(USER_DB_FILE, index=False)
            print("✅ Atif is now admin and duplicates removed!")
    except Exception as e:
        print(f"Error fixing database: {e}")


# Run the fix when module is imported (one-time)
fix_atif_admin()