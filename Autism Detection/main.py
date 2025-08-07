import sys
import os

# Add the backend and ml_models directories to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'ml_models'))

from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import json
import numpy as np
import pandas as pd
from datetime import datetime
import cv2
from PIL import Image
import io
import base64

# Try to import the full ML models, fallback to simplified version
try:
    from ml_models import AutismDetectionModel
    print("✅ Using full ML models with scikit-learn")
except ImportError:
    from ml_models_simple import AutismDetectionModel
    print("⚠️ Using simplified ML models (scikit-learn not available)")

# Try to import the full image processor, fallback to simplified version
try:
    from image_processor import ImageProcessor
    print("✅ Using full image processor with face_recognition")
except ImportError:
    from image_processor_simple import SimpleImageProcessor as ImageProcessor
    print("⚠️ Using simplified image processor (face_recognition not available)")

from chatbot import AutismChatbot

# Create Flask app with proper template and static paths
app = Flask(__name__, 
           template_folder='frontend/templates',
           static_folder='frontend/static')

app.secret_key = 'autism_detection_secret_key'
CORS(app)

# Initialize models
ml_model = AutismDetectionModel()
chatbot = AutismChatbot()
image_processor = ImageProcessor()

# Store user sessions
user_sessions = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/screening')
def screening():
    return render_template('screening.html')

@app.route('/image-analysis')
def image_analysis():
    return render_template('image_analysis.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/chatbot')
def chatbot_interface():
    return render_template('chatbot.html')

@app.route('/api/text-screening', methods=['POST'])
def text_screening():
    try:
        data = request.get_json()
        questionnaire_data = data.get('questionnaire', {})
        
        # Process questionnaire data
        prediction, confidence, risk_level = ml_model.predict_text(questionnaire_data)
        
        # Store results in session
        session_id = session.get('session_id', str(datetime.now().timestamp()))
        session['session_id'] = session_id
        
        if session_id not in user_sessions:
            user_sessions[session_id] = {
                'text_screening': [],
                'image_analysis': [],
                'chat_history': []
            }
        
        result = {
            'prediction': prediction,
            'confidence': confidence,
            'risk_level': risk_level,
            'timestamp': datetime.now().isoformat(),
            'type': 'text_screening'
        }
        
        user_sessions[session_id]['text_screening'].append(result)
        
        return jsonify({
            'success': True,
            'result': result,
            'recommendations': ml_model.get_recommendations(prediction, risk_level)
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/image-analysis', methods=['POST'])
def image_analysis_api():
    try:
        data = request.get_json()
        image_data = data.get('image', '')
        
        # Decode base64 image
        image_bytes = base64.b64decode(image_data.split(',')[1])
        image = Image.open(io.BytesIO(image_bytes))
        
        # Process image
        features = image_processor.extract_features(image)
        prediction, confidence = ml_model.predict_image(features)
        
        # Store results
        session_id = session.get('session_id', str(datetime.now().timestamp()))
        session['session_id'] = session_id
        
        if session_id not in user_sessions:
            user_sessions[session_id] = {
                'text_screening': [],
                'image_analysis': [],
                'chat_history': []
            }
        
        result = {
            'prediction': prediction,
            'confidence': confidence,
            'features_detected': features,
            'timestamp': datetime.now().isoformat(),
            'type': 'image_analysis'
        }
        
        user_sessions[session_id]['image_analysis'].append(result)
        
        return jsonify({
            'success': True,
            'result': result,
            'recommendations': ml_model.get_recommendations(prediction, 'high' if confidence > 0.7 else 'medium')
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/chatbot', methods=['POST'])
def chatbot_api():
    try:
        data = request.get_json()
        message = data.get('message', '')
        
        # Get chatbot response
        response = chatbot.get_response(message)
        
        # Store chat history
        session_id = session.get('session_id', str(datetime.now().timestamp()))
        session['session_id'] = session_id
        
        if session_id not in user_sessions:
            user_sessions[session_id] = {
                'text_screening': [],
                'image_analysis': [],
                'chat_history': []
            }
        
        chat_entry = {
            'user_message': message,
            'bot_response': response,
            'timestamp': datetime.now().isoformat()
        }
        
        user_sessions[session_id]['chat_history'].append(chat_entry)
        
        return jsonify({
            'success': True,
            'response': response
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/dashboard-data')
def dashboard_data():
    try:
        session_id = session.get('session_id')
        if session_id and session_id in user_sessions:
            user_data = user_sessions[session_id]
            
            # Calculate statistics
            total_screenings = len(user_data['text_screening']) + len(user_data['image_analysis'])
            avg_confidence = 0
            if total_screenings > 0:
                confidences = []
                for screening in user_data['text_screening']:
                    confidences.append(screening['confidence'])
                for analysis in user_data['image_analysis']:
                    confidences.append(analysis['confidence'])
                avg_confidence = sum(confidences) / len(confidences)
            
            return jsonify({
                'success': True,
                'data': {
                    'total_screenings': total_screenings,
                    'text_screenings': len(user_data['text_screening']),
                    'image_analyses': len(user_data['image_analysis']),
                    'chat_messages': len(user_data['chat_history']),
                    'average_confidence': avg_confidence,
                    'recent_results': user_data['text_screening'][-5:] + user_data['image_analysis'][-5:],
                    'chat_history': user_data['chat_history'][-10:]
                }
            })
        else:
            return jsonify({
                'success': True,
                'data': {
                    'total_screenings': 0,
                    'text_screenings': 0,
                    'image_analyses': 0,
                    'chat_messages': 0,
                    'average_confidence': 0,
                    'recent_results': [],
                    'chat_history': []
                }
            })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
