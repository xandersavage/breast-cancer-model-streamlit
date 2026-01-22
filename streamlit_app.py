"""
Main Streamlit Application

This is the entry point for the Streamlit app.
Run with: streamlit run frontend/streamlit_app.py
"""

import streamlit as st
from config import settings
from utils import api_client
from components import (
    render_sidebar,
    render_input_form,
    render_example_cases,
    render_prediction_result,
    render_error_message,
    render_disclaimer
)

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
# This MUST be the first Streamlit command
st.set_page_config(
    page_title=settings.APP_TITLE,
    page_icon=settings.PAGE_ICON,
    layout="wide",  # Use full width of the browser
    initial_sidebar_state="expanded",  # Sidebar starts open
    menu_items={
        'Get Help': 'https://github.com/yourusername/your-repo',  # Update with your repo
        'Report a bug': 'https://github.com/yourusername/your-repo/issues',
        'About': f"""
        # {settings.APP_TITLE}
        
        An AI-powered tool for breast cancer prediction based on cell nucleus measurements.
        
        **Version**: 1.0.0
        **Environment**: {settings.ENVIRONMENT}
        """
    }
)

# ============================================================================
# CUSTOM CSS STYLING
# ============================================================================
# This adds custom styling to make the app look more polished
st.markdown("""
    <style>
    /* Main content area */
    .main {
        padding: 2rem;
    }
    
    /* Headers */
    h1 {
        color: #2c3e50;
        padding-bottom: 1rem;
    }
    
    h2 {
        color: #34495e;
        padding-top: 1rem;
    }
    
    h3 {
        color: #7f8c8d;
    }
    
    /* Buttons */
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3rem;
        font-weight: 600;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #f8f9fa;
        color: #2c3e50;
    }
    
    /* Ensure all text elements in sidebar are visible with dark color */
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span:not([class*="st"]),
    [data-testid="stSidebar"] div:not([class*="stButton"]):not([class*="stAlert"]),
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] h4,
    [data-testid="stSidebar"] li,
    [data-testid="stSidebar"] a,
    [data-testid="stSidebar"] strong,
    [data-testid="stSidebar"] em,
    [data-testid="stSidebar"] code,
    [data-testid="stSidebar"] pre,
    [data-testid="stSidebar"] .stMarkdown,
    [data-testid="stSidebar"] .stText,
    [data-testid="stSidebar"] .element-container {
        color: #2c3e50 !important;
    }
    
    /* Ensure Streamlit alert boxes in sidebar have visible text */
    [data-testid="stSidebar"] .stAlert p,
    [data-testid="stSidebar"] .stAlert span,
    [data-testid="stSidebar"] .stAlert div {
        color: inherit !important;
    }
    
    /* Fix for mobile sidebar transparency issue */
    @media (max-width: 768px) {
        [data-testid="stSidebar"] {
            background-color: #f8f9fa !important;
            opacity: 1 !important;
            color: #2c3e50 !important;
        }
        
        [data-testid="stSidebar"] > div:first-child {
            background-color: #f8f9fa !important;
            opacity: 1 !important;
        }
        
        /* Ensure sidebar content is visible */
        [data-testid="stSidebar"] * {
            opacity: 1 !important;
        }
        
        /* Ensure all text elements remain visible on mobile */
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] div,
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] h4,
        [data-testid="stSidebar"] li,
        [data-testid="stSidebar"] a,
        [data-testid="stSidebar"] strong,
        [data-testid="stSidebar"] em,
        [data-testid="stSidebar"] code,
        [data-testid="stSidebar"] pre {
            color: #2c3e50 !important;
        }
    }
    
    /* Info boxes */
    .stAlert {
        border-radius: 5px;
    }
    
    /* Progress bar */
    .stProgress > div > div > div > div {
        background-color: #3498db;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================
# Session state persists data between reruns
# We use it to store prediction results

if 'prediction_result' not in st.session_state:
    st.session_state.prediction_result = None

if 'show_results' not in st.session_state:
    st.session_state.show_results = False

# ============================================================================
# MAIN APP LAYOUT
# ============================================================================

def main():
    """
    Main application function
    
    This orchestrates the entire app flow:
    1. Render sidebar
    2. Show header and instructions
    3. Collect user inputs
    4. Make prediction on button click
    5. Display results
    """
    
    # Render sidebar (always visible)
    render_sidebar()
    
    # ========================================================================
    # HEADER SECTION
    # ========================================================================
    st.title("🎗️ Breast Cancer Prediction System")
    
    st.markdown("""
    Welcome to the Breast Cancer Prediction Tool. This application uses machine learning 
    to analyze cell nucleus measurements and predict whether a tumor is benign or malignant.
    """)
    
    # Important notice banner
    st.info("""
    ℹ️ **How to use**: 
    1. Adjust the measurement sliders below or try an example case
    2. Click "🔬 Predict" to analyze the tumor
    3. Review the prediction and confidence level
    
    **Note**: This tool is for educational purposes only and should not replace professional medical advice.
    """)
    
    st.markdown("---")
    
    # ========================================================================
    # EXAMPLE CASES SECTION
    # ========================================================================
    render_example_cases()
    
    # ========================================================================
    # INPUT FORM SECTION
    # ========================================================================
    # Collect all user inputs
    features = render_input_form()
    
    # ========================================================================
    # PREDICTION BUTTON
    # ========================================================================
    st.markdown("---")
    
    # Create columns for button layout
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        predict_button = st.button(
            "🔬 Predict Tumor Type",
            type="primary",  # Makes it stand out (blue color)
            use_container_width=True
        )
    
    # ========================================================================
    # PREDICTION LOGIC
    # ========================================================================
    if predict_button:
        # Show a spinner while processing
        with st.spinner("🔄 Analyzing tumor characteristics..."):
            # Call the API
            success, result = api_client.predict(features)
            
            if success:
                # Store result in session state so it persists
                st.session_state.prediction_result = result
                st.session_state.show_results = True
            else:
                # Handle error
                st.session_state.prediction_result = result
                st.session_state.show_results = False
    
    # ========================================================================
    # RESULTS DISPLAY SECTION
    # ========================================================================
    if st.session_state.show_results and st.session_state.prediction_result:
        # Successful prediction
        render_prediction_result(st.session_state.prediction_result)
        
        # Add option to make another prediction
        st.markdown("---")
        if st.button("🔄 Make Another Prediction", use_container_width=True):
            st.session_state.prediction_result = None
            st.session_state.show_results = False
            st.rerun()
    
    elif st.session_state.prediction_result and not st.session_state.show_results:
        # Error occurred
        error_msg = st.session_state.prediction_result.get(
            "error", 
            "An unknown error occurred"
        )
        render_error_message(error_msg)
    
    # ========================================================================
    # DISCLAIMER SECTION (always visible at bottom)
    # ========================================================================
    render_disclaimer()
    
    # ========================================================================
    # FOOTER
    # ========================================================================
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #7f8c8d; padding: 2rem 0;'>
        <p>Built with ❤️ using Streamlit and FastAPI</p>
        <p style='font-size: 0.9rem;'>
            Based on the Wisconsin Breast Cancer Dataset | For Educational Use Only
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# APP ENTRY POINT
# ============================================================================
if __name__ == "__main__":
    main()