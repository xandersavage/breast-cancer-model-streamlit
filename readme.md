# Breast Cancer Prediction - Streamlit Frontend

A production-grade Streamlit web application for breast cancer tumor prediction.

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- Your FastAPI backend running (see main project README)

### Installation

1. **Navigate to the frontend directory:**

   ```bash
   cd frontend
   ```

2. **Create a virtual environment (recommended):**

   ```bash
   python -m venv venv

   # Activate it:
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

1. **Make sure your FastAPI backend is running:**

   ```bash
   # From project root:
   uvicorn app.main:app --reload
   ```

   Verify it's working by visiting: http://localhost:8000/docs

2. **Run the Streamlit app:**

   ```bash
   # From the frontend directory:
   streamlit run streamlit_app.py
   ```

   The app will open automatically in your browser at: http://localhost:8501

## 📁 Project Structure

```
frontend/
├── streamlit_app.py          # Main entry point
├── components/                # UI components
│   ├── __init__.py
│   ├── sidebar.py            # Sidebar with info and health check
│   ├── input_form.py         # Input form for features
│   └── results_display.py    # Results visualization
├── utils/                     # Helper functions
│   ├── __init__.py
│   └── api_client.py         # API communication
├── config/                    # Configuration
│   ├── __init__.py
│   └── settings.py           # App settings
├── assets/                    # Static files (optional)
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## 🎨 Features

### User Interface

- **Interactive Input Form**: Sliders for all tumor measurements
- **Example Cases**: Pre-filled benign and malignant examples
- **Real-time Validation**: Input validation before submission
- **Responsive Design**: Works on desktop and mobile

### Results Display

- **Visual Indicators**: Color-coded predictions (green/red)
- **Confidence Scores**: Probability visualization with progress bars
- **Contextual Guidance**: Confidence-based recommendations
- **Medical Disclaimer**: Clear warnings about tool limitations

### System Features

- **Health Monitoring**: Real-time backend status check
- **Error Handling**: Graceful error messages with troubleshooting
- **Session State**: Maintains prediction history during session
- **Professional Styling**: Custom CSS for polished appearance

## ⚙️ Configuration

### Environment Settings

Edit `config/settings.py` to customize:

- **API URL**: Change `API_BASE_URL` for production deployment
- **Feature Ranges**: Adjust min/max values for sliders
- **Default Values**: Set different starting values
- **Descriptions**: Update feature descriptions

### Environment Variables

You can override settings with environment variables:

```bash
# Set environment (development or production)
export ENVIRONMENT=production

# Set custom API URL
export API_BASE_URL=https://your-api.com
```

Then run:

```bash
streamlit run streamlit_app.py
```

## 🚢 Deployment

### Streamlit Cloud (Easiest)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Select `frontend/streamlit_app.py` as the main file
5. Add environment variables:
   - `ENVIRONMENT=production`
   - `API_BASE_URL=https://your-deployed-api.com`

### Docker Deployment

Create `frontend/Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:

```bash
docker build -t cancer-prediction-frontend .
docker run -p 8501:8501 -e API_BASE_URL=http://your-api:8000 cancer-prediction-frontend
```

## 🔧 Troubleshooting

### "Cannot connect to API"

**Problem**: Frontend can't reach the backend.

**Solutions**:

1. Verify backend is running: `curl http://localhost:8000/api/v1/system//health`
2. Check the API URL in `config/settings.py`
3. Ensure no firewall blocking port 8000
4. Check backend logs for errors

### "Model not available"

**Problem**: Backend is running but model isn't loaded.

**Solutions**:

1. Check backend logs for model loading errors
2. Verify `models/model_v1.pkl` exists
3. Check `MODEL_PATH` in backend `config.py`
4. Restart the backend

### Sliders not updating with example cases

**Problem**: Clicking example buttons doesn't update sliders.

**Solution**: Clear browser cache and refresh (Ctrl+F5)

### Import errors

**Problem**: `ModuleNotFoundError` when running the app.

**Solutions**:

1. Ensure you're in the virtual environment
2. Run: `pip install -r requirements.txt`
3. If running from wrong directory, use full path:
   ```bash
   cd /path/to/project/root
   streamlit run frontend/streamlit_app.py
   ```

## 📚 Understanding the Code

### How Streamlit Works

Streamlit apps run from top to bottom on every interaction:

1. User changes a slider
2. Entire script reruns
3. Streamlit is smart about caching and only updates what changed

### Session State

We use `st.session_state` to persist data between reruns:

```python
st.session_state.prediction_result = result  # Stores result
```

### Components Architecture

Each component is a pure function that renders UI:

```python
def render_input_form() -> Dict[str, float]:
    # Renders form
    return features  # Returns user inputs
```

This makes testing and reusing components easy!

## 🧪 Testing

### Manual Testing Checklist

- [ ] Backend health indicator shows "Connected"
- [ ] All sliders move smoothly
- [ ] Example buttons load correct values
- [ ] Prediction button triggers analysis
- [ ] Results display correctly for both benign/malignant
- [ ] Error messages show when backend is down
- [ ] Disclaimer is visible
- [ ] Mobile view looks good

### Automated Testing (Future Enhancement)

You can add pytest tests for components:

```python
# tests/test_components.py
from frontend.components import render_input_form

def test_input_form():
    # Test component logic
    pass
```

## 🎓 Learning Resources

**Streamlit Documentation**: https://docs.streamlit.io
**Streamlit Gallery**: https://streamlit.io/gallery
**Community Forum**: https://discuss.streamlit.io

## 📝 Future Enhancements

Ideas for extending this app:

1. **Batch Predictions**: Upload CSV files for multiple predictions
2. **History Tracking**: Save past predictions to database
3. **Feature Importance**: Visualize which features influenced prediction
4. **Model Comparison**: Compare multiple model versions
5. **User Authentication**: Add login for personalized experience
6. **Export Results**: Download predictions as PDF reports
7. **Dark Mode**: Add theme toggle
8. **Internationalization**: Support multiple languages

## 🤝 Contributing

Contributions are welcome! Areas to improve:

- UI/UX enhancements
- Additional visualizations
- Performance optimizations
- Accessibility improvements
- Documentation

## 📄 License

[Your License Here]

## ⚠️ Disclaimer

This application is for educational and research purposes only. It is not intended to provide medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for medical concerns.

---

**Built with** ❤️ **using Streamlit and FastAPI**
