import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os
import cv2
from PIL import Image
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator

class AutismDetectionModel:
    def __init__(self):
        self.text_model = None
        self.image_model = None
        self.scaler = StandardScaler()
        self.load_or_train_models()
        
    def load_or_train_models(self):
        """Load existing models or train new ones"""
        if os.path.exists('models/text_model.pkl') and os.path.exists('models/image_model.h5'):
            self.load_models()
        else:
            self.train_models()
    
    def load_models(self):
        """Load pre-trained models"""
        try:
            self.text_model = joblib.load('models/text_model.pkl')
            self.image_model = tf.keras.models.load_model('models/image_model.h5')
            self.scaler = joblib.load('models/scaler.pkl')
            print("Models loaded successfully")
        except Exception as e:
            print(f"Error loading models: {e}")
            self.train_models()
    
    def train_models(self):
        """Train the machine learning models"""
        # Create models directory
        os.makedirs('models', exist_ok=True)
        
        # Train text-based model
        self.train_text_model()
        
        # Train image-based model
        self.train_image_model()
        
        # Save models
        self.save_models()
    
    def train_text_model(self):
        """Train the text-based screening model using decision tree and random forest"""
        # Sample questionnaire data (in real implementation, use actual dataset)
        # This is a simplified version - replace with actual autism screening dataset
        
        # Generate synthetic data for demonstration
        np.random.seed(42)
        n_samples = 1000
        
        # Create synthetic questionnaire responses
        data = {
            'social_interaction': np.random.randint(0, 3, n_samples),
            'communication': np.random.randint(0, 3, n_samples),
            'repetitive_behaviors': np.random.randint(0, 3, n_samples),
            'sensory_sensitivity': np.random.randint(0, 3, n_samples),
            'eye_contact': np.random.randint(0, 3, n_samples),
            'joint_attention': np.random.randint(0, 3, n_samples),
            'play_skills': np.random.randint(0, 3, n_samples),
            'language_development': np.random.randint(0, 3, n_samples),
            'motor_skills': np.random.randint(0, 3, n_samples),
            'emotional_regulation': np.random.randint(0, 3, n_samples)
        }
        
        # Create target labels (autism risk)
        # Higher scores indicate higher risk
        total_score = sum(data.values())
        labels = (total_score > np.median(total_score)).astype(int)
        
        # Create DataFrame
        df = pd.DataFrame(data)
        df['autism_risk'] = labels
        
        # Split data
        X = df.drop('autism_risk', axis=1)
        y = df['autism_risk']
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train Random Forest
        self.text_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.text_model.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = self.text_model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Text model accuracy: {accuracy:.3f}")
    
    def train_image_model(self):
        """Train the image-based detection model using CNN"""
        # Create a simple CNN for facial expression analysis
        self.image_model = Sequential([
            Conv2D(32, (3, 3), activation='relu', input_shape=(64, 64, 3)),
            MaxPooling2D(2, 2),
            Conv2D(64, (3, 3), activation='relu'),
            MaxPooling2D(2, 2),
            Conv2D(64, (3, 3), activation='relu'),
            Flatten(),
            Dense(64, activation='relu'),
            Dropout(0.5),
            Dense(1, activation='sigmoid')
        ])
        
        self.image_model.compile(
            optimizer='adam',
            loss='binary_crossentropy',
            metrics=['accuracy']
        )
        
        # For demonstration, we'll create synthetic image data
        # In real implementation, use actual facial expression dataset
        print("Image model created (synthetic data used for demonstration)")
    
    def save_models(self):
        """Save trained models"""
        try:
            joblib.dump(self.text_model, 'models/text_model.pkl')
            joblib.dump(self.scaler, 'models/scaler.pkl')
            self.image_model.save('models/image_model.h5')
            print("Models saved successfully")
        except Exception as e:
            print(f"Error saving models: {e}")
    
    def predict_text(self, questionnaire_data):
        """Predict autism risk from questionnaire data"""
        try:
            # Convert questionnaire data to feature vector
            features = self.extract_text_features(questionnaire_data)
            
            # Scale features
            features_scaled = self.scaler.transform([features])
            
            # Make prediction
            prediction = self.text_model.predict(features_scaled)[0]
            confidence = self.text_model.predict_proba(features_scaled)[0].max()
            
            # Determine risk level
            if confidence > 0.8:
                risk_level = 'high'
            elif confidence > 0.6:
                risk_level = 'medium'
            else:
                risk_level = 'low'
            
            return prediction, confidence, risk_level
        
        except Exception as e:
            print(f"Error in text prediction: {e}")
            return 0, 0.5, 'low'
    
    def predict_image(self, features):
        """Predict autism risk from image features"""
        try:
            # For demonstration, use a simple heuristic based on features
            # In real implementation, use the trained CNN model
            
            # Calculate prediction based on facial features
            gaze_consistency = features.get('gaze_consistency', 0.5)
            facial_expression = features.get('facial_expression', 0.5)
            eye_contact = features.get('eye_contact', 0.5)
            
            # Simple scoring system
            score = (gaze_consistency + facial_expression + eye_contact) / 3
            
            # Determine prediction and confidence
            if score < 0.4:
                prediction = 1  # High risk
                confidence = 0.8
            elif score < 0.6:
                prediction = 1  # Medium risk
                confidence = 0.6
            else:
                prediction = 0  # Low risk
                confidence = 0.7
            
            return prediction, confidence
        
        except Exception as e:
            print(f"Error in image prediction: {e}")
            return 0, 0.5
    
    def extract_text_features(self, questionnaire_data):
        """Extract features from questionnaire data"""
        # Map questionnaire responses to numerical features
        feature_mapping = {
            'social_interaction': 0,
            'communication': 0,
            'repetitive_behaviors': 0,
            'sensory_sensitivity': 0,
            'eye_contact': 0,
            'joint_attention': 0,
            'play_skills': 0,
            'language_development': 0,
            'motor_skills': 0,
            'emotional_regulation': 0
        }
        
        # Update with actual questionnaire data
        for key, value in questionnaire_data.items():
            if key in feature_mapping:
                feature_mapping[key] = int(value)
        
        return list(feature_mapping.values())
    
    def get_recommendations(self, prediction, risk_level):
        """Get recommendations based on prediction results"""
        recommendations = {
            'low': [
                "Continue monitoring developmental milestones",
                "Maintain regular pediatric check-ups",
                "Engage in age-appropriate social activities",
                "Monitor language and communication development"
            ],
            'medium': [
                "Schedule consultation with developmental pediatrician",
                "Consider early intervention services",
                "Implement structured routines and visual schedules",
                "Focus on social skills development",
                "Monitor sensory sensitivities"
            ],
            'high': [
                "Immediate consultation with autism specialist",
                "Begin early intervention program",
                "Consider Applied Behavior Analysis (ABA) therapy",
                "Implement comprehensive support plan",
                "Connect with autism support groups",
                "Schedule comprehensive developmental evaluation"
            ]
        }
        
        return recommendations.get(risk_level, recommendations['low']) 