import numpy as np
import pandas as pd
import os
import json
from datetime import datetime

class SimpleAutismDetectionModel:
    def __init__(self):
        self.scaler_params = None
        self.model_weights = None
        self.load_or_train_models()
        
    def load_or_train_models(self):
        """Load existing models or train new ones"""
        if os.path.exists('models/simple_model.json'):
            self.load_models()
        else:
            self.train_models()
    
    def load_models(self):
        """Load pre-trained models"""
        try:
            with open('models/simple_model.json', 'r') as f:
                data = json.load(f)
                self.model_weights = data['weights']
                self.scaler_params = data['scaler']
            print("Simple models loaded successfully")
        except Exception as e:
            print(f"Error loading models: {e}")
            self.train_models()
    
    def train_models(self):
        """Train the simplified machine learning models"""
        # Create models directory
        os.makedirs('models', exist_ok=True)
        
        # Generate synthetic training data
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
        total_score = sum(data.values())
        labels = (total_score > np.median(total_score)).astype(int)
        
        # Create DataFrame
        df = pd.DataFrame(data)
        df['autism_risk'] = labels
        
        # Calculate feature statistics for scaling
        feature_means = df.drop('autism_risk', axis=1).mean()
        feature_stds = df.drop('autism_risk', axis=1).std()
        
        # Simple logistic regression weights
        X = df.drop('autism_risk', axis=1).values
        y = df['autism_risk'].values
        
        # Normalize features
        X_normalized = (X - feature_means.values) / feature_stds.values
        
        # Simple logistic regression implementation
        weights = self.simple_logistic_regression(X_normalized, y)
        
        # Save model parameters
        self.model_weights = weights.tolist()
        self.scaler_params = {
            'means': feature_means.to_dict(),
            'stds': feature_stds.to_dict()
        }
        
        self.save_models()
    
    def simple_logistic_regression(self, X, y, learning_rate=0.01, epochs=1000):
        """Simple logistic regression implementation"""
        n_features = X.shape[1]
        weights = np.zeros(n_features)
        
        for epoch in range(epochs):
            # Forward pass
            z = np.dot(X, weights)
            predictions = 1 / (1 + np.exp(-z))
            
            # Backward pass
            gradient = np.dot(X.T, (predictions - y)) / len(y)
            weights -= learning_rate * gradient
        
        return weights
    
    def save_models(self):
        """Save trained models"""
        try:
            model_data = {
                'weights': self.model_weights,
                'scaler': self.scaler_params
            }
            with open('models/simple_model.json', 'w') as f:
                json.dump(model_data, f)
            print("Simple models saved successfully")
        except Exception as e:
            print(f"Error saving models: {e}")
    
    def predict_text(self, questionnaire_data):
        """Predict autism risk from questionnaire data"""
        try:
            # Convert questionnaire data to feature vector
            features = self.extract_text_features(questionnaire_data)
            
            # Scale features
            features_scaled = self.scale_features(features)
            
            # Make prediction
            z = np.dot(features_scaled, self.model_weights)
            prediction_prob = 1 / (1 + np.exp(-z))
            prediction = 1 if prediction_prob > 0.5 else 0
            
            # Calculate confidence
            confidence = max(prediction_prob, 1 - prediction_prob)
            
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
            # Simple heuristic based on features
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
    
    def scale_features(self, features):
        """Scale features using saved parameters"""
        if self.scaler_params is None:
            return features
        
        means = np.array(list(self.scaler_params['means'].values()))
        stds = np.array(list(self.scaler_params['stds'].values()))
        
        # Avoid division by zero
        stds = np.where(stds == 0, 1, stds)
        
        return (np.array(features) - means) / stds
    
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

# Alias for compatibility
AutismDetectionModel = SimpleAutismDetectionModel 