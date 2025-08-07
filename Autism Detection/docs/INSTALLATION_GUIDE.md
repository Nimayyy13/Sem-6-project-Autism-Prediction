# Installation Guide - Autism Detection System

## 🚀 Quick Start (Recommended)

### Option 1: Automatic Installation (Windows)
```bash
python install_windows.py
```

### Option 2: Manual Installation
```bash
pip install -r requirements.txt
```

### Option 3: Simplified Installation (No ML Dependencies)
```bash
pip install -r requirements_simple.txt
```

## 🔧 Troubleshooting Visual C++ Build Tools Error

### Problem
You're seeing this error:
```
Microsoft Visual C++ 14.0 or greater is required. Get it with "Microsoft C++ Build Tools"
```

### Solutions

#### Solution 1: Use Pre-compiled Wheels (Recommended)
```bash
# Install with pre-compiled wheels
pip install scikit-learn --only-binary=all
pip install tensorflow-cpu --only-binary=all
```

#### Solution 2: Install Visual C++ Build Tools
1. Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Run the installer
3. Select "C++ build tools" workload
4. Install (requires ~2GB space)

#### Solution 3: Use Simplified Version
The system includes a simplified version that works without scikit-learn:
```bash
pip install -r requirements_simple.txt
```

## 📦 Package Versions

### Full Version (with ML)
- Flask==2.3.3
- scikit-learn==1.2.2
- opencv-python==4.7.0.72
- numpy==1.23.5
- pandas==1.5.3
- tensorflow-cpu==2.12.0
- Pillow==9.5.0
- matplotlib==3.7.1
- seaborn==0.12.2
- plotly==5.14.1
- dash==2.9.3
- flask-cors==4.0.0
- joblib==1.2.0
- requests==2.28.2
- python-dotenv==1.0.0

### Simplified Version (without ML)
- Flask==2.3.3
- flask-cors==4.0.0
- numpy==1.23.5
- pandas==1.5.3
- Pillow==9.5.0
- matplotlib==3.7.1
- requests==2.28.2
- python-dotenv==1.0.0

## 🧪 Testing Installation

### Test System Components
```bash
python test_system.py
```

### Test Individual Components
```python
# Test imports
python -c "import flask, numpy, pandas, cv2; print('✅ All imports successful')"

# Test ML models
python -c "from ml_models import AutismDetectionModel; print('✅ ML models working')"

# Test simplified models
python -c "from ml_models_simple import AutismDetectionModel; print('✅ Simplified models working')"
```

## 🌐 Running the Application

### Start the Web Server
```bash
python run.py
```

### Access the Application
Open your browser and go to: `http://localhost:5000`

## 🔍 Common Issues and Solutions

### Issue 1: "Microsoft Visual C++ 14.0 or greater is required"
**Solution**: Use the Windows installation script
```bash
python install_windows.py
```

### Issue 2: "No module named 'sklearn'"
**Solution**: Install scikit-learn with wheels
```bash
pip install scikit-learn --only-binary=all
```

### Issue 3: "No module named 'tensorflow'"
**Solution**: Install TensorFlow CPU version
```bash
pip install tensorflow-cpu
```

### Issue 4: "Permission denied" on Windows
**Solution**: Run as administrator or use virtual environment
```bash
# Create virtual environment
python -m venv autism_env
autism_env\Scripts\activate
pip install -r requirements.txt
```

### Issue 5: "Port 5000 already in use"
**Solution**: Change port or kill existing process
```bash
# Change port in app.py
app.run(debug=True, host='0.0.0.0', port=5001)
```

## 📋 System Requirements

### Minimum Requirements
- Python 3.8 or higher
- 4GB RAM
- 2GB free disk space
- Web browser with camera support

### Recommended Requirements
- Python 3.9 or higher
- 8GB RAM
- 5GB free disk space
- Modern web browser (Chrome, Firefox, Edge)

## 🔒 Security Notes

### Development Mode
The application runs in debug mode by default. For production:
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

### Environment Variables
Create a `.env` file for configuration:
```env
FLASK_ENV=development
SECRET_KEY=your_secret_key_here
DEBUG=True
```

## 📚 Additional Resources

### Documentation
- [README.md](README.md) - Complete project documentation
- [DATASETS.md](DATASETS.md) - Dataset sources and links
- [test_system.py](test_system.py) - System testing script

### Support
- Check the [GitHub Issues](https://github.com/yourusername/autism-detection-system/issues)
- Review the [FAQ section](README.md#faq)
- Contact: support@autismdetection.com

## 🎯 Feature Comparison

| Feature | Full Version | Simplified Version |
|---------|-------------|-------------------|
| Text Screening | ✅ Random Forest | ✅ Simple Logistic Regression |
| Image Analysis | ✅ CNN + OpenCV | ✅ OpenCV Only |
| Chatbot | ✅ Full AI | ✅ Full AI |
| Dashboard | ✅ Complete | ✅ Complete |
| Installation | ⚠️ Complex | ✅ Easy |

## 🚀 Quick Commands

### Install Everything
```bash
python install_windows.py
```

### Install Simplified Version
```bash
pip install -r requirements_simple.txt
```

### Test Installation
```bash
python test_system.py
```

### Run Application
```bash
python run.py
```

### Access Web Interface
Open: http://localhost:5000

---

**Note**: The simplified version provides all core functionality without requiring complex ML dependencies. It's perfect for testing and development. 