import cv2
import numpy as np
from PIL import Image
import face_recognition
import dlib
import math

class ImageProcessor:
    def __init__(self):
        # Initialize face detection models
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        
        # Initialize dlib face detector and landmark predictor
        try:
            self.detector = dlib.get_frontal_face_detector()
            self.predictor = dlib.shape_predictor('shape_predictor_68_face_landmarks.dat')
        except:
            print("Warning: dlib models not found. Using OpenCV fallback.")
            self.detector = None
            self.predictor = None
    
    def extract_features(self, image):
        """Extract facial features for autism detection"""
        try:
            # Convert PIL image to OpenCV format
            if isinstance(image, Image.Image):
                image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            else:
                image_cv = image
            
            # Extract features
            features = {
                'gaze_consistency': self.analyze_gaze_consistency(image_cv),
                'facial_expression': self.analyze_facial_expression(image_cv),
                'eye_contact': self.analyze_eye_contact(image_cv),
                'facial_symmetry': self.analyze_facial_symmetry(image_cv),
                'attention_focus': self.analyze_attention_focus(image_cv)
            }
            
            return features
        
        except Exception as e:
            print(f"Error extracting features: {e}")
            return {
                'gaze_consistency': 0.5,
                'facial_expression': 0.5,
                'eye_contact': 0.5,
                'facial_symmetry': 0.5,
                'attention_focus': 0.5
            }
    
    def analyze_gaze_consistency(self, image):
        """Analyze gaze consistency and tracking"""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) == 0:
                return 0.5
            
            # Analyze eye regions for gaze direction
            gaze_scores = []
            for (x, y, w, h) in faces:
                roi_gray = gray[y:y+h, x:x+w]
                eyes = self.eye_cascade.detectMultiScale(roi_gray)
                
                for (ex, ey, ew, eh) in eyes:
                    eye_roi = roi_gray[ey:ey+eh, ex:ex+ew]
                    # Simple gaze analysis based on eye region intensity
                    gaze_score = self.calculate_gaze_score(eye_roi)
                    gaze_scores.append(gaze_score)
            
            if gaze_scores:
                return np.mean(gaze_scores)
            return 0.5
        
        except Exception as e:
            print(f"Error in gaze analysis: {e}")
            return 0.5
    
    def analyze_facial_expression(self, image):
        """Analyze facial expressions and emotional responses"""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) == 0:
                return 0.5
            
            expression_scores = []
            for (x, y, w, h) in faces:
                face_roi = gray[y:y+h, x:x+w]
                # Analyze facial features for expression
                expression_score = self.calculate_expression_score(face_roi)
                expression_scores.append(expression_score)
            
            if expression_scores:
                return np.mean(expression_scores)
            return 0.5
        
        except Exception as e:
            print(f"Error in expression analysis: {e}")
            return 0.5
    
    def analyze_eye_contact(self, image):
        """Analyze eye contact patterns"""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) == 0:
                return 0.5
            
            eye_contact_scores = []
            for (x, y, w, h) in faces:
                roi_gray = gray[y:y+h, x:x+w]
                eyes = self.eye_cascade.detectMultiScale(roi_gray)
                
                if len(eyes) >= 2:  # Both eyes detected
                    eye_contact_score = 0.7  # Good eye contact
                elif len(eyes) == 1:  # One eye detected
                    eye_contact_score = 0.5  # Moderate eye contact
                else:
                    eye_contact_score = 0.3  # Poor eye contact
                
                eye_contact_scores.append(eye_contact_score)
            
            if eye_contact_scores:
                return np.mean(eye_contact_scores)
            return 0.5
        
        except Exception as e:
            print(f"Error in eye contact analysis: {e}")
            return 0.5
    
    def analyze_facial_symmetry(self, image):
        """Analyze facial symmetry"""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) == 0:
                return 0.5
            
            symmetry_scores = []
            for (x, y, w, h) in faces:
                face_roi = gray[y:y+h, x:x+w]
                # Calculate facial symmetry
                symmetry_score = self.calculate_symmetry_score(face_roi)
                symmetry_scores.append(symmetry_score)
            
            if symmetry_scores:
                return np.mean(symmetry_scores)
            return 0.5
        
        except Exception as e:
            print(f"Error in symmetry analysis: {e}")
            return 0.5
    
    def analyze_attention_focus(self, image):
        """Analyze attention focus and engagement"""
        try:
            # Combine multiple features for attention analysis
            gaze_score = self.analyze_gaze_consistency(image)
            expression_score = self.analyze_facial_expression(image)
            eye_contact_score = self.analyze_eye_contact(image)
            
            # Calculate attention focus score
            attention_score = (gaze_score + expression_score + eye_contact_score) / 3
            return attention_score
        
        except Exception as e:
            print(f"Error in attention analysis: {e}")
            return 0.5
    
    def calculate_gaze_score(self, eye_roi):
        """Calculate gaze direction score from eye region"""
        try:
            # Simple heuristic based on eye region intensity
            mean_intensity = np.mean(eye_roi)
            std_intensity = np.std(eye_roi)
            
            # Normalize to 0-1 range
            score = (mean_intensity - 50) / 100
            score = max(0, min(1, score))
            
            return score
        
        except:
            return 0.5
    
    def calculate_expression_score(self, face_roi):
        """Calculate facial expression score"""
        try:
            # Simple heuristic based on face region features
            # In real implementation, use more sophisticated expression analysis
            
            # Calculate local binary patterns or other texture features
            mean_intensity = np.mean(face_roi)
            std_intensity = np.std(face_roi)
            
            # Normalize to 0-1 range
            score = (mean_intensity - 100) / 100
            score = max(0, min(1, score))
            
            return score
        
        except:
            return 0.5
    
    def calculate_symmetry_score(self, face_roi):
        """Calculate facial symmetry score"""
        try:
            height, width = face_roi.shape
            
            # Split face into left and right halves
            mid_point = width // 2
            left_half = face_roi[:, :mid_point]
            right_half = face_roi[:, mid_point:]
            
            # Flip right half for comparison
            right_half_flipped = cv2.flip(right_half, 1)
            
            # Calculate similarity between left and flipped right
            if left_half.shape == right_half_flipped.shape:
                similarity = np.corrcoef(left_half.flatten(), right_half_flipped.flatten())[0, 1]
                if np.isnan(similarity):
                    similarity = 0.5
            else:
                similarity = 0.5
            
            # Convert to 0-1 score
            symmetry_score = (similarity + 1) / 2
            return symmetry_score
        
        except:
            return 0.5
    
    def detect_facial_landmarks(self, image):
        """Detect facial landmarks using dlib"""
        try:
            if self.detector is None or self.predictor is None:
                return None
            
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = self.detector(gray)
            
            if len(faces) == 0:
                return None
            
            landmarks = []
            for face in faces:
                shape = self.predictor(gray, face)
                landmarks.append(shape)
            
            return landmarks
        
        except Exception as e:
            print(f"Error detecting landmarks: {e}")
            return None
    
    def process_image_sequence(self, images):
        """Process a sequence of images for temporal analysis"""
        try:
            features_sequence = []
            for image in images:
                features = self.extract_features(image)
                features_sequence.append(features)
            
            # Calculate temporal consistency
            temporal_scores = self.calculate_temporal_consistency(features_sequence)
            
            return temporal_scores
        
        except Exception as e:
            print(f"Error processing image sequence: {e}")
            return {}
    
    def calculate_temporal_consistency(self, features_sequence):
        """Calculate temporal consistency of features"""
        try:
            if len(features_sequence) < 2:
                return {}
            
            # Calculate variance of each feature across time
            temporal_scores = {}
            for feature_name in features_sequence[0].keys():
                values = [f[feature_name] for f in features_sequence]
                variance = np.var(values)
                mean_value = np.mean(values)
                
                # Lower variance indicates higher consistency
                consistency_score = 1 / (1 + variance)
                temporal_scores[feature_name] = {
                    'consistency': consistency_score,
                    'mean_value': mean_value,
                    'variance': variance
                }
            
            return temporal_scores
        
        except Exception as e:
            print(f"Error calculating temporal consistency: {e}")
            return {} 