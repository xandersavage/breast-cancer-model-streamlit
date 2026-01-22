"""
Results Display Component

This component visualizes prediction results in an intuitive, user-friendly way.
"""

import streamlit as st
from typing import Dict

def render_prediction_result(result: Dict):
    """
    Displays the prediction result with visual indicators
    
    Args:
        result: Dictionary containing prediction and probability
            Example: {
                "prediction": "Benign",
                "probability": 0.85,
                "status": "success"
            }
    """
    
    prediction = result.get("prediction", "Unknown")
    probability = result.get("probability", 0.0)
    
    # Determine if it's benign or malignant
    is_malignant = prediction.lower() == "malignant"
    
    # Set colors and icons based on prediction
    if is_malignant:
        color = "red"
        icon = "🔴"
        confidence_label = "Malignancy Probability"
    else:
        color = "green"
        icon = "🟢"
        confidence_label = "Benign Probability"
        # For benign, show the complement probability
        probability = 1 - probability
    
    # Create a prominent result box
    st.markdown("---")
    st.markdown("## 🎯 Prediction Results")
    
    # Display the main prediction
    st.markdown(
        f"""
        <div style="
            padding: 30px;
            border-radius: 10px;
            background-color: {'#ffe6e6' if is_malignant else '#e6ffe6'};
            border-left: 5px solid {color};
            margin: 20px 0;
        ">
            <h1 style="color: {color}; margin: 0;">
                {icon} {prediction}
            </h1>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Display confidence/probability
    st.markdown(f"### {confidence_label}")
    
    # Progress bar for visual representation
    st.progress(probability)
    
    # Show percentage
    st.metric(
        label="Confidence Level",
        value=f"{probability * 100:.1f}%"
    )
    
    # Add interpretation guide
    st.markdown("---")
    st.markdown("### 📖 Understanding Your Results")
    
    if is_malignant:
        st.warning("""
        **Malignant Prediction**: The model indicates this tumor has characteristics 
        associated with malignant (cancerous) cells.
        
        **Important**: This is a prediction tool, not a diagnosis. Please consult 
        with a healthcare professional for proper medical evaluation and diagnosis.
        """)
        
        # Add guidance based on confidence
        if probability > 0.8:
            st.info("**High Confidence**: The model is quite certain about this prediction.")
        elif probability > 0.6:
            st.info("**Moderate Confidence**: The model shows reasonable certainty, but further testing is advisable.")
        else:
            st.info("**Lower Confidence**: The model is less certain. Additional testing is strongly recommended.")
    
    else:
        st.success("""
        **Benign Prediction**: The model indicates this tumor has characteristics 
        associated with benign (non-cancerous) cells.
        
        **Important**: This is a prediction tool, not a diagnosis. Please consult 
        with a healthcare professional for proper medical evaluation and follow-up.
        """)
        
        # Add guidance based on confidence
        if probability > 0.8:
            st.info("**High Confidence**: The model is quite certain about this prediction.")
        elif probability > 0.6:
            st.info("**Moderate Confidence**: The model shows reasonable certainty.")
        else:
            st.info("**Lower Confidence**: The model is less certain. Consider consulting a healthcare professional.")
    
    # Technical details in an expander
    with st.expander("🔬 Technical Details"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Raw Probability Values:**")
            st.write(f"- Malignant: {result.get('probability', 0.0):.4f}")
            st.write(f"- Benign: {1 - result.get('probability', 0.0):.4f}")
        
        with col2:
            st.markdown("**Classification:**")
            st.write(f"- Predicted Class: {prediction}")
            st.write(f"- Confidence: {max(probability, 1-probability) * 100:.2f}%")

def render_error_message(error: str):
    """
    Displays error messages in a user-friendly way
    
    Args:
        error: Error message string
    """
    st.error(f"❌ **Error**: {error}")
    
    # Add troubleshooting tips
    with st.expander("🔧 Troubleshooting"):
        st.markdown("""
        **Common issues:**
        
        1. **Backend not running**: Make sure your FastAPI server is running
           ```bash
           # Run from your project root:
           uvicorn app.main:app --reload
           ```
        
        2. **Wrong URL**: Check that the API URL in settings matches your backend
        
        3. **Model not loaded**: Check your backend logs to ensure the model loaded correctly
        
        4. **Network issues**: Verify you can access the backend health endpoint
        """)

def render_disclaimer():
    """
    Renders important medical disclaimer
    
    This is crucial for medical applications - users must understand
    this is not a replacement for professional medical advice.
    """
    st.markdown("---")
    st.markdown("### ⚠️ Medical Disclaimer")
    
    st.warning("""
    **IMPORTANT NOTICE:**
    
    This tool is for educational and research purposes only. It is NOT intended to:
    - Replace professional medical advice
    - Provide medical diagnosis
    - Guide treatment decisions
    
    The predictions made by this model are based on statistical patterns and may not 
    be accurate in all cases. Always consult with qualified healthcare professionals 
    for medical concerns and proper diagnosis.
    
    The developers and maintainers of this tool are not responsible for any decisions 
    made based on its predictions.
    """)