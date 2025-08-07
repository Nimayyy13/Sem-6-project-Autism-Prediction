# Autism Detection System - Organized Project Structure

A comprehensive web application for early autism detection using machine learning, computer vision, and AI chatbot technology. The project is now organized into clear components for better maintainability and scalability.

## 🏗️ Project Structure

```
autism-detection-system/
├── 📁 backend/                    # Backend API and Server Logic
│   ├── app.py                    # Main Flask application (legacy)
│   ├── chatbot.py                # AI Chatbot implementation
│   ├── requirements_simple.txt   # Simplified dependencies
│   ├── requirements.txt          # Full dependencies
│   └── run.py                    # Backend startup script
│
├── 📁 frontend/                   # Frontend Web Interface
│   ├── templates/                # HTML Templates
│   │   ├── index.html           # Homepage
│   │   ├── screening.html       # Text-based screening
│   │   ├── image_analysis.html  # Image analysis interface
│   │   ├── dashboard.html       # Analytics dashboard
│   │   └── chatbot.html         # AI chatbot interface
│   └── static/                   # Static assets (CSS, JS, images)
│
├── 📁 ml_models/                  # Machine Learning Components
│   ├── ml_models.py             # Full ML models (scikit-learn)
│   ├── ml_models_simple.py      # Simplified ML models (numpy only)
│   ├── image_processor.py       # Full image processing (face_recognition)
│   ├── image_processor_simple.py # Simplified image processing (OpenCV)
│   └── models/                   # Trained model files
│       └── simple_model.json    # Pre-trained model data
│
├── 📁 docs/                       # Documentation
│   ├── README.md                # Main documentation
│   ├── INSTALLATION_GUIDE.md    # Installation instructions
│   └── DATASETS.md              # Dataset information
│
├── main.py                       # Main application entry point
├── run.py                        # Project startup script
└── README.md                     # This file
```

## 🎯 Component Classification

### 🤖 Machine Learning Components (`ml_models/`)
- **Purpose**: Core AI/ML functionality for autism detection
- **Files**:
  - `ml_models.py` - Full ML implementation with scikit-learn
  - `ml_models_simple.py` - Simplified ML using only numpy
  - `image_processor.py` - Advanced image processing with face_recognition
  - `image_processor_simple.py` - Basic image processing with OpenCV
  - `models/` - Directory for trained model files

### 🖥️ Frontend Components (`frontend/`)
- **Purpose**: User interface and web presentation
- **Files**:
  - `templates/` - HTML templates for all pages
  - `static/` - CSS, JavaScript, and static assets
- **Technologies**: HTML5, CSS3, JavaScript, Bootstrap 5

### ⚙️ Backend Components (`backend/`)
- **Purpose**: Server-side logic and API endpoints
- **Files**:
  - `app.py` - Flask application (legacy)
  - `chatbot.py` - AI chatbot implementation
  - `requirements*.txt` - Python dependencies
- **Technologies**: Flask, Python, RESTful APIs

### 📚 Documentation (`docs/`)
- **Purpose**: Project documentation and guides
- **Files**:
  - `README.md` - Main project documentation
  - `INSTALLATION_GUIDE.md` - Setup instructions
  - `DATASETS.md` - Information about training data

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation & Running

1. **Clone and Navigate**:
   ```bash
   cd "Autism Detection/Autism Detection"
   ```

2. **Run the Application**:
   ```bash
   python run.py
   ```
   or
   ```bash
   python main.py
   ```

3. **Access the Application**:
   - Open your browser and go to: `http://localhost:5000`
   - The application will automatically use simplified models if full dependencies aren't available

## 🔧 Features by Component

### Machine Learning Features
- ✅ **Text-based Screening**: Behavioral questionnaire analysis
- ✅ **Image Analysis**: Facial expression and gaze pattern detection
- ✅ **Risk Assessment**: Confidence scoring and risk level classification
- ✅ **Model Fallbacks**: Automatic fallback to simplified models

### Frontend Features
- ✅ **Responsive Design**: Works on desktop and mobile devices
- ✅ **Real-time Camera**: Live camera analysis with enhanced error handling
- ✅ **Interactive Dashboard**: Progress tracking and analytics
- ✅ **AI Chatbot Interface**: Natural language interaction

### Backend Features
- ✅ **RESTful APIs**: Clean API endpoints for all features
- ✅ **Session Management**: User session tracking and data persistence
- ✅ **Error Handling**: Comprehensive error handling and logging
- ✅ **CORS Support**: Cross-origin resource sharing enabled

## 📊 API Endpoints

### Core Endpoints
- `GET /` - Homepage
- `GET /screening` - Text-based screening interface
- `GET /image-analysis` - Image analysis interface
- `GET /dashboard` - Analytics dashboard
- `GET /chatbot` - AI chatbot interface

### API Endpoints
- `POST /api/text-screening` - Process behavioral questionnaire
- `POST /api/image-analysis` - Analyze uploaded/captured images
- `POST /api/chatbot` - Get AI chatbot responses
- `GET /api/dashboard-data` - Retrieve user analytics data

## 🛠️ Development

### Adding New Features
1. **ML Models**: Add new models in `ml_models/` directory
2. **Frontend**: Add new templates in `frontend/templates/`
3. **Backend**: Add new API endpoints in `main.py`
4. **Documentation**: Update relevant files in `docs/`

### Testing
- The application includes automatic fallback mechanisms
- Test with both full and simplified dependencies
- Verify camera functionality on different browsers

## 🔍 Troubleshooting

### Camera Issues
- Use `http://localhost:5000` instead of IP address
- Check browser camera permissions
- Use file upload as fallback

### Dependency Issues
- Use `requirements_simple.txt` for basic functionality
- Install full dependencies for advanced features
- Check Python version compatibility

## 📈 Performance

### Optimizations
- Simplified models for faster processing
- Efficient image processing with OpenCV
- Minimal dependencies for deployment
- Automatic model fallbacks

### Scalability
- Modular architecture for easy scaling
- Separate concerns (ML, Frontend, Backend)
- Clean API design for microservices

## 🤝 Contributing

1. Follow the organized structure
2. Add documentation for new features
3. Test with both simplified and full dependencies
4. Maintain backward compatibility

## 📄 License

This project is designed for educational and research purposes in autism detection and early intervention.

---

**Note**: This organized structure makes the project more maintainable, scalable, and easier to understand for developers and researchers.
