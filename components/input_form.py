"""
Input Form Component

This component renders the form where users input tumor measurements.
It handles validation and returns the user's inputs.
"""

import streamlit as st
from typing import Dict
from config import settings

def render_input_form() -> Dict[str, float]:
    """
    Renders the input form for cancer prediction features
    
    This function creates an interactive form with sliders for each feature.
    Users can adjust the values, and the form validates inputs automatically.
    
    Returns:
        Dict[str, float]: Dictionary containing all feature values
        
    Example:
        >>> features = render_input_form()
        >>> # User interacts with sliders
        >>> print(features)
        {'radius_mean': 13.5, 'texture_mean': 18.2, ...}
    """
    
    # Create a form container - this groups inputs together visually
    st.subheader("📊 Enter Tumor Cell Measurements")
    
    # Add helpful instructions
    st.markdown("""
    Adjust the sliders below based on the cell nucleus measurements from the biopsy.
    All measurements are computed from a digitized image of a fine needle aspirate (FNA) of a breast mass.
    """)
    
    # Create a dictionary to store all inputs
    features = {}
    
    # We'll organize inputs in columns for better layout
    # Create 2 columns for a cleaner look
    col1, col2 = st.columns(2)
    
    # Column 1: First three features
    with col1:
        # Radius Mean
        st.markdown("### Radius")
        features["radius_mean"] = st.slider(
            label="Mean Radius",
            min_value=settings.FEATURE_RANGES["radius_mean"][0],
            max_value=settings.FEATURE_RANGES["radius_mean"][1],
            value=settings.FEATURE_DEFAULTS["radius_mean"],
            step=0.1,
            help=settings.FEATURE_DESCRIPTIONS["radius_mean"],
            key="radius_mean"  # Unique key for this widget
        )
        
        # Texture Mean
        st.markdown("### Texture")
        features["texture_mean"] = st.slider(
            label="Mean Texture",
            min_value=settings.FEATURE_RANGES["texture_mean"][0],
            max_value=settings.FEATURE_RANGES["texture_mean"][1],
            value=settings.FEATURE_DEFAULTS["texture_mean"],
            step=0.1,
            help=settings.FEATURE_DESCRIPTIONS["texture_mean"],
            key="texture_mean"
        )
        
        # Perimeter Mean
        st.markdown("### Perimeter")
        features["perimeter_mean"] = st.slider(
            label="Mean Perimeter",
            min_value=settings.FEATURE_RANGES["perimeter_mean"][0],
            max_value=settings.FEATURE_RANGES["perimeter_mean"][1],
            value=settings.FEATURE_DEFAULTS["perimeter_mean"],
            step=1.0,
            help=settings.FEATURE_DESCRIPTIONS["perimeter_mean"],
            key="perimeter_mean"
        )
    
    # Column 2: Last two features
    with col2:
        # Smoothness Mean
        st.markdown("### Smoothness")
        features["smoothness_mean"] = st.slider(
            label="Mean Smoothness",
            min_value=settings.FEATURE_RANGES["smoothness_mean"][0],
            max_value=settings.FEATURE_RANGES["smoothness_mean"][1],
            value=settings.FEATURE_DEFAULTS["smoothness_mean"],
            step=0.001,
            help=settings.FEATURE_DESCRIPTIONS["smoothness_mean"],
            key="smoothness_mean",
            format="%.3f"  # Show 3 decimal places
        )
        
        # Compactness Mean
        st.markdown("### Compactness")
        features["compactness_mean"] = st.slider(
            label="Mean Compactness",
            min_value=settings.FEATURE_RANGES["compactness_mean"][0],
            max_value=settings.FEATURE_RANGES["compactness_mean"][1],
            value=settings.FEATURE_DEFAULTS["compactness_mean"],
            step=0.001,
            help=settings.FEATURE_DESCRIPTIONS["compactness_mean"],
            key="compactness_mean",
            format="%.3f"
        )
    
    # Add some spacing
    st.markdown("---")
    
    # Display current values in an expandable section (optional, nice for verification)
    with st.expander("📋 View Current Input Values"):
        st.json(features)  # Show as formatted JSON
    
    return features

def render_example_cases():
    """
    Renders buttons for pre-filled example cases
    
    This helps users understand what typical benign vs malignant values look like.
    When clicked, these buttons will update the slider values.
    """
    
    st.markdown("### 💡 Try Example Cases")
    st.markdown("Not sure where to start? Try these example cases:")
    
    col1, col2 = st.columns(2)
    
    # Example of a typical benign case
    benign_example = {
        "radius_mean": 12.0,
        "texture_mean": 17.5,
        "perimeter_mean": 75.0,
        "smoothness_mean": 0.085,
        "compactness_mean": 0.070
    }
    
    # Example of a typical malignant case
    malignant_example = {
        "radius_mean": 19.5,
        "texture_mean": 25.0,
        "perimeter_mean": 130.0,
        "smoothness_mean": 0.120,
        "compactness_mean": 0.180
    }
    
    with col1:
        if st.button("🟢 Load Benign Example", use_container_width=True):
            # Store in session state so sliders update
            for key, value in benign_example.items():
                st.session_state[key] = value
            st.rerun()  # Rerun to update sliders
    
    with col2:
        if st.button("🔴 Load Malignant Example", use_container_width=True):
            for key, value in malignant_example.items():
                st.session_state[key] = value
            st.rerun()
    
    st.markdown("---")