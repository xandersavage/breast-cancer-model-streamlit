"""
Sidebar Component

Renders the sidebar with navigation, information, and settings.
"""

import streamlit as st
from utils import api_client
from config import settings

def render_sidebar():
    """
    Renders the sidebar with app information and health status
    
    The sidebar is always visible and provides:
    - App information
    - Backend health status
    - About section
    - Feature information
    """
    
    with st.sidebar:
        # App header
        st.markdown("# 🎗️ Breast Cancer")
        st.markdown("# Prediction Tool")
        st.markdown("---")
        
        # Backend health check
        st.markdown("### 🔌 Backend Status")
        
        # Create a placeholder for the status indicator
        status_placeholder = st.empty()
        
        # Check API health
        is_healthy, message = api_client.check_health()
        
        if is_healthy:
            status_placeholder.success(f"✅ Connected: {message}")
        else:
            status_placeholder.error(f"❌ Disconnected: {message}")
            
            # Show troubleshooting info if disconnected
            with st.expander("Need help?"):
                st.markdown("""
                **Is your backend running?**
                
                Start it with:
                ```bash
                uvicorn app.main:app --reload
                ```
                
                Check it's accessible at:
                ```
                http://localhost:8000/docs
                ```
                """)
        
        st.markdown("---")
        
        # About section
        st.markdown("### 📚 About")
        st.markdown("""
        This application uses machine learning to predict whether 
        a breast tumor is **benign** (non-cancerous) or **malignant** 
        (cancerous) based on cell nucleus measurements.
        
        **Dataset**: Wisconsin Breast Cancer Dataset
        
        **Features**: 5 key measurements from cell nucleus images
        """)
        
        st.markdown("---")
        
        # Feature guide
        st.markdown("### 📊 Feature Guide")
        
        with st.expander("What do these measurements mean?"):
            for feature, description in settings.FEATURE_DESCRIPTIONS.items():
                # Make the feature name more readable
                readable_name = feature.replace("_", " ").title()
                st.markdown(f"**{readable_name}**")
                st.markdown(f"_{description}_")
                st.markdown("")
        
        st.markdown("---")
        
        # Model information
        st.markdown("### 🤖 Model Info")
        
        with st.expander("Technical Details"):
            st.markdown(f"""
            **Environment**: `{settings.ENVIRONMENT}`
            
            **API Endpoint**: 
            ```
            {settings.API_BASE_URL}
            ```
            
            **Model Features**: {len(settings.FEATURE_DESCRIPTIONS)}
            
            **Prediction Classes**:
            - Benign (0)
            - Malignant (1)
            """)
        
        st.markdown("---")
        
        # Footer
        st.markdown("### ℹ️ Information")
        st.markdown("""
        **Version**: 1.0.0
        
        **For**: Educational purposes
        
        **Not**: Medical diagnosis
        """)
        
        # Add a refresh button for health check
        if st.button("🔄 Refresh Status", use_container_width=True):
            st.rerun()

def render_navigation():
    """
    Optional: Add navigation if you want multiple pages
    
    For now, we have a single page, but this shows how you'd add navigation
    """
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🧭 Navigation")
    
    # Radio buttons for page selection
    page = st.sidebar.radio(
        "Go to:",
        ["Prediction", "About Model", "Documentation"],
        label_visibility="collapsed"
    )
    
    return page