import streamlit as st
import auth
import os
import pandas as pd

# Page config
st.set_page_config(
    page_title="Mental Health Analysis",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom CSS
def load_css():
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main Background - Beautiful gradient */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: visible;}

    /* Keep sidebar toggle button visible and functional */
    [data-testid="collapsedControl"] {
        display: block !important;
        visibility: visible !important;
        opacity: 1 !important;
    }
    
    /* Glass morphism login container */
    .glass-container {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(20px);
        border-radius: 30px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        padding: 3rem;
        animation: fadeInUp 0.8s ease-out;
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Brain Icon Container */
    .brain-icon-container {
        width: 140px;
        height: 140px;
        background: linear-gradient(135deg, #FFD54F 0%, #FF9800 100%);
        border-radius: 35px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 2rem auto;
        box-shadow: 0 15px 35px rgba(255, 152, 0, 0.4);
        animation: float 3s ease-in-out infinite;
        transform: rotate(-5deg);
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0) rotate(-5deg); }
        50% { transform: translateY(-10px) rotate(-5deg); }
    }
    
    .brain-icon {
        font-size: 5rem;
        filter: drop-shadow(0 4px 8px rgba(0, 0, 0, 0.2));
    }
    
    /* Title Styling */
    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ffffff 0%, #f0f0f0 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin: 1rem 0 0.5rem 0;
        line-height: 1.2;
        text-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
    }
    
    .subtitle {
        font-size: 1.1rem;
        color: rgba(255, 255, 255, 0.95);
        text-align: center;
        margin-bottom: 2.5rem;
        font-weight: 400;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Form Container with enhanced glass effect */
    .form-box {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 25px;
        padding: 2.5rem 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.8);
    }
    
    /* Input Fields - Modern style */
    .stTextInput > div > div > input {
        border: 2px solid #E8E8E8 !important;
        border-radius: 15px !important;
        padding: 0.9rem 1.2rem !important;
        font-size: 1rem !important;
        background: #FAFAFA !important;
        color: #333 !important;
        transition: all 0.3s ease !important;
        font-weight: 500 !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea !important;
        background: white !important;
        box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1) !important;
        transform: translateY(-2px);
    }
    
    /* Primary Button - Gradient */
    .stButton > button {
        background: rgba(255, 255, 255, 0.2) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.3) !important;
        border-radius: 15px !important;
        padding: 0.75rem 1rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        height: auto !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        text-align: left !important;
        backdrop-filter: blur(10px);
    }
    
    .stButton > button:hover {
        background: rgba(255, 255, 255, 0.3) !important;
        border-color: white !important;
        transform: translateX(5px) !important;
    }

    /* Style for the ACTIVE navigation button */
    .nav-button-active > button {
        background: rgba(255, 255, 255, 0.4) !important;
        border-color: white !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1) !important;
    }
    
    /* Links */
    .link-text {
        text-align: center;
        margin-top: 1.5rem;
        font-size: 1rem;
        color: rgba(255, 255, 255, 0.95);
        font-weight: 500;
    }
    
    .link-text a {
        color: white;
        text-decoration: none;
        font-weight: 700;
        border-bottom: 2px solid rgba(255, 255, 255, 0.5);
        padding-bottom: 2px;
        transition: all 0.3s ease;
    }
    
    .link-text a:hover {
        border-bottom-color: white;
    }
    
    .forgot-password {
        text-align: center;
        margin-top: 1rem;
    }
    
    .forgot-password a {
        color: #667eea;
        text-decoration: none;
        font-weight: 600;
        font-size: 0.9rem;
        transition: all 0.3s ease;
    }
    
    .forgot-password a:hover {
        color: #764ba2;
    }
    
    /* Dashboard Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        padding: 2rem 1rem;
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: white;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 2.2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Success/Error Messages */
    .stAlert {
        border-radius: 15px;
        border: none;
        backdrop-filter: blur(10px);
    }
    
    /* Headers */
    h1 {
        color: #667eea;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    h2, h3 {
        color: #333;
        font-weight: 600;
    }
    
    /* Decorative Elements */
    .decorative-circle {
        position: fixed;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.1);
        pointer-events: none;
        animation: float 6s ease-in-out infinite;
    }
    
    .circle-1 {
        width: 300px;
        height: 300px;
        top: -150px;
        right: -150px;
    }
    
    .circle-2 {
        width: 200px;
        height: 200px;
        bottom: -100px;
        left: -100px;
        animation-delay: -3s;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

load_css()

# Initialize Auth
auth.check_auth()

# Main App Logic
def main():
    if not st.session_state.logged_in:
        login_page()
    else:
        dashboard()

def login_page():
    # Decorative circles
    st.markdown("""
    <div class="decorative-circle circle-1"></div>
    <div class="decorative-circle circle-2"></div>
    """, unsafe_allow_html=True)
    
    # Center the form
    col1, col2, col3 = st.columns([1, 2.5, 1])
    
    with col2:
        st.markdown('', unsafe_allow_html=True)
        
        # Header with brain icon
        st.markdown("""
        <div>
            <div class="brain-icon-container">
                <div class="brain-icon">🧠</div>
            </div>
            <h1 class="main-title">Welcome to MindCare</h1>
            <p class="subtitle">Your journey to better mental health starts here</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Check which form to show
        if 'show_register' not in st.session_state:
            st.session_state.show_register = False
        
        if st.session_state.show_register:
            show_register_form()
        else:
            show_login_form()
        
        st.markdown('</div>', unsafe_allow_html=True)

def show_login_form():
    st.markdown('<h3 style="text-align: center; color: #333; margin-bottom: 1.5rem; font-weight: 700;">Sign In to Your Account</h3>', unsafe_allow_html=True)
    
    # Username field
    username = st.text_input("👤 Username", key="login_user", placeholder="Enter your username")
    
    # Password field
    password = st.text_input("🔒 Password", type="password", key="login_pw", placeholder="Enter your password")
    
    # Forgot password
    st.markdown("""
    <div class="forgot-password">
        <a href="#" onclick="return false;">Forgot Password?</a>
    </div>
    """, unsafe_allow_html=True)
    
    # Login button
    if st.button("🚀 LOGIN", use_container_width=True, key="login_btn"):
        if username and password:
            if auth.login_user(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.role = auth.get_user_role(username)
                # Initialize the page to Home on first login
                st.session_state.current_page = "Home" 
                st.success("✅ Welcome back! Logging you in...")
                st.rerun()
            else:
                st.error("❌ Invalid credentials. Please try again.")
        else:
            st.warning("⚠️ Please fill in all fields")
    
    # Switch to register
    st.markdown("""
    <div class="link-text">
        Don't have an account? <a href="#" onclick="return false;">Create one now</a>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("✨ Create New Account", key="goto_register", use_container_width=True):
        st.session_state.show_register = True
        st.rerun()

def show_register_form():
    st.markdown('<div class="form-box">', unsafe_allow_html=True)
    st.markdown('<h3 style="text-align: center; color: #333; margin-bottom: 1.5rem; font-weight: 700;">Create Your Account</h3>', unsafe_allow_html=True)
    
    # Username field
    new_user = st.text_input("👤 Username", key="reg_user", placeholder="Choose a username")
    
    # Email field
    new_email = st.text_input("📧 Email", key="reg_email", placeholder="Enter your email")
    
    # Password field
    new_pw = st.text_input("🔒 Password", type="password", key="reg_pw", placeholder="Create a password")
    
    # Confirm password field
    confirm_pw = st.text_input("🔐 Confirm Password", type="password", key="reg_cpw", placeholder="Confirm your password")
    
    # Register button
    if st.button("🎉 CREATE ACCOUNT", use_container_width=True, key="register_btn"):
        if not new_user or not new_email or not new_pw or not confirm_pw:
            st.warning("⚠️ Please fill in all fields")
        elif new_pw != confirm_pw:
            st.error("❌ Passwords do not match")
        elif len(new_pw) < 4:
            st.error("❌ Password must be at least 4 characters")
        elif '@' not in new_email:
            st.error("❌ Please enter a valid email address")
        else:
            # Check if first user (make admin)
            role = 'user'
            try:
                if not os.path.exists(auth.USER_DB_FILE):
                    role = 'admin'
                else:
                    df = pd.read_csv(auth.USER_DB_FILE)
                    if df.empty:
                        role = 'admin'
            except:
                role = 'admin'
            
            if new_user.lower() == 'admin':
                role = 'admin'
                
            success, msg = auth.register_user(new_user, new_email, new_pw, role)
            if success:
                st.success(f"✅ {msg}")
                st.balloons()
                st.info("👉 Click below to go to login")
            else:
                st.error(f"❌ {msg}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Switch to login
    st.markdown("""
    <div class="link-text">
        Already have an account? <a href="#" onclick="return false;">Sign in here</a>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔑 Back to Login", key="goto_login", use_container_width=True):
        st.session_state.show_register = False
        st.rerun()

def dashboard():
    # Initialize session state for the current page if it doesn't exist
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "Home"

    # Sidebar Navigation
    st.sidebar.markdown(f"""
        <div style='text-align: center; padding: 1.5rem 0 2rem 0;'>
            <div style='font-size: 3.5rem; margin-bottom: 1rem;'>🧠</div>
            <h2 style='color: white; margin: 0; font-weight: 700;'>MindCare</h2>
            <p style='color: rgba(255,255,255,0.9); font-size: 0.95rem; margin-top: 0.8rem;'>
                Welcome back,<br><strong style='font-size: 1.1rem;'>{st.session_state.username}</strong>
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("<p style='color: rgba(255,255,255,0.7); font-size: 0.85rem; text-align: center; margin-bottom: 1rem;'>NAVIGATION</p>", unsafe_allow_html=True)
    
    # Define navigation items
    nav_items = [
        {"name": "Home", "icon": "🏠"},
        {"name": "About", "icon": "ℹ️"},
        {"name": "Prevention", "icon": "🛡️"},
        {"name": "Treatments", "icon": "💊"},
        {"name": "History", "icon": "📊"},
        {"name": "Prediction", "icon": "🔮"},
    ]

    # Add Admin Panel if user is admin
    if st.session_state.get('role') == 'admin':
        nav_items.append({"name": "Admin Panel", "icon": "⚙️"})

    # Create a button for each navigation item
    for item in nav_items:
        # Check if this button is for the current page
        is_active = st.session_state.current_page == item['name']
        
        # Use a unique key for each button
        button_key = f"nav_{item['name'].lower().replace(' ', '_')}"
        
        # Add a custom class to the active button's container for styling
        if is_active:
            st.markdown(f'<div class="nav-button-active">', unsafe_allow_html=True)
        
        if st.sidebar.button(f"{item['icon']} {item['name']}", key=button_key, use_container_width=True):
            st.session_state.current_page = item['name']
            st.rerun()

        if is_active:
            st.markdown('</div>', unsafe_allow_html=True)

    st.sidebar.markdown("---")
    st.sidebar.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
    if st.sidebar.button("🚪 LOGOUT", use_container_width=True):
        auth.logout()
    
    # Page Routing based on the session state
    if st.session_state.current_page == "Home":
        import views.home as home
        home.show()
    elif st.session_state.current_page == "About":
        import views.about as about
        about.show()
    elif st.session_state.current_page == "Prevention":
        import views.prevention as prevention
        prevention.show()
    elif st.session_state.current_page == "Treatments":
        import views.treatments as treatments
        treatments.show()
    elif st.session_state.current_page == "History":
        import views.history as history
        history.show()
    elif st.session_state.current_page == "Prediction":
        import views.prediction as prediction
        prediction.show()
    elif st.session_state.current_page == "Admin Panel":
        import views.admin as admin
        admin.show()

if __name__ == "__main__":
    main()