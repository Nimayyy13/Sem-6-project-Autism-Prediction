import cv2
import numpy as np
from PIL import Image
import math

class SimpleImageProcessor:
    def __init__(self):
        # Initialize face detection models using OpenCV
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        
        # Check if cascade files are available
        if self.face_cascade.empty():
            print("Warning: Face cascade not loaded")
        if self.eye_cascade.empty():
            print("Warning: Eye cascade not loaded")
    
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
                    # Calculate eye contact based on eye position and size
                    eye_contact_score = self.calculate_eye_contact_score(eyes, (w, h))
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
                symmetry_score = self.calculate_symmetry_score(face_roi)
                symmetry_scores.append(symmetry_score)
            
            if symmetry_scores:
                return np.mean(symmetry_scores)
            return 0.5
        
        except Exception as e:
            print(f"Error in symmetry analysis: {e}")
            return 0.5
    
    def analyze_attention_focus(self, image):
        """Analyze attention focus and concentration"""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) == 0:
                return 0.5
            
            # Simple attention analysis based on face position and size
            attention_scores = []
            for (x, y, w, h) in faces:
                # Calculate attention based on face size and position
                face_area = w * h
                image_area = image.shape[0] * image.shape[1]
                face_ratio = face_area / image_area
                
                # Normalize attention score
                attention_score = min(1.0, face_ratio * 10)  # Scale factor
                attention_scores.append(attention_score)
            
            if attention_scores:
                return np.mean(attention_scores)
            return 0.5
        
        except Exception as e:
            print(f"Error in attention analysis: {e}")
            return 0.5
    
    def calculate_gaze_score(self, eye_roi):
        """Calculate gaze score based on eye region analysis"""
        try:
            if eye_roi.size == 0:
                return 0.5
            
            # Simple gaze analysis based on eye region intensity and variance
            mean_intensity = np.mean(eye_roi)
            variance = np.var(eye_roi)
            
            # Normalize scores
            intensity_score = mean_intensity / 255.0
            variance_score = min(1.0, variance / 1000.0)
            
            # Combine scores
            gaze_score = (intensity_score + variance_score) / 2
            return max(0.0, min(1.0, gaze_score))
        
        except Exception as e:
            print(f"Error calculating gaze score: {e}")
            return 0.5
    
    def calculate_expression_score(self, face_roi):
        """Calculate expression score based on facial features"""
        try:
            if face_roi.size == 0:
                return 0.5
            
            # Simple expression analysis based on facial texture and edges
            edges = cv2.Canny(face_roi, 50, 150)
            edge_density = np.sum(edges > 0) / edges.size
            
            # Normalize score
            expression_score = min(1.0, edge_density * 5)
            return max(0.0, min(1.0, expression_score))
        
        except Exception as e:
            print(f"Error calculating expression score: {e}")
            return 0.5
    
    def calculate_eye_contact_score(self, eyes, face_size):
        """Calculate eye contact score based on eye positions"""
        try:
            if len(eyes) < 2:
                return 0.5
            
            # Calculate distance between eyes
            eye_centers = []
            for (ex, ey, ew, eh) in eyes:
                center_x = ex + ew // 2
                center_y = ey + eh // 2
                eye_centers.append((center_x, center_y))
            
            if len(eye_centers) >= 2:
                # Calculate eye distance
                eye_distance = math.sqrt((eye_centers[0][0] - eye_centers[1][0])**2 + 
                                       (eye_centers[0][1] - eye_centers[1][1])**2)
                
                # Normalize by face width
                face_width = face_size[0]
                normalized_distance = eye_distance / face_width
                
                # Score based on typical eye distance (should be around 0.3-0.4 of face width)
                if 0.2 <= normalized_distance <= 0.5:
                    return 0.8
                else:
                    return 0.3
            
            return 0.5
        
        except Exception as e:
            print(f"Error calculating eye contact score: {e}")
            return 0.5
    
    def calculate_symmetry_score(self, face_roi):
        """Calculate facial symmetry score"""
        try:
            if face_roi.size == 0:
                return 0.5
            
            height, width = face_roi.shape
            
            # Split face into left and right halves
            left_half = face_roi[:, :width//2]
            right_half = face_roi[:, width//2:]
            
            # Flip right half to compare with left
            right_half_flipped = cv2.flip(right_half, 1)
            
            # Ensure both halves have same size
            min_width = min(left_half.shape[1], right_half_flipped.shape[1])
            left_half = left_half[:, :min_width]
            right_half_flipped = right_half_flipped[:, :min_width]
            
            # Calculate difference
            diff = cv2.absdiff(left_half, right_half_flipped)
            symmetry_score = 1.0 - (np.mean(diff) / 255.0)
            
            return max(0.0, min(1.0, symmetry_score))
        
        except Exception as e:
            print(f"Error calculating symmetry score: {e}")
            return 0.5
    
    def process_image_sequence(self, images):
        """Process a sequence of images for temporal analysis"""
        try:
            features_sequence = []
            for image in images:
                features = self.extract_features(image)
                features_sequence.append(features)
            
            # Calculate temporal consistency
            temporal_score = self.calculate_temporal_consistency(features_sequence)
            
            return {
                'features_sequence': features_sequence,
                'temporal_consistency': temporal_score
            }
        
        except Exception as e:
            print(f"Error processing image sequence: {e}")
            return {
                'features_sequence': [],
                'temporal_consistency': 0.5
            }
    
    def calculate_temporal_consistency(self, features_sequence):
        """Calculate temporal consistency of features across frames"""
        try:
            if len(features_sequence) < 2:
                return 0.5
            
            # Calculate variance of each feature across frames
            feature_names = ['gaze_consistency', 'facial_expression', 'eye_contact', 
                           'facial_symmetry', 'attention_focus']
            
            consistency_scores = []
            for feature_name in feature_names:
                values = [f[feature_name] for f in features_sequence]
                variance = np.var(values)
                # Lower variance = higher consistency
                consistency = max(0.0, 1.0 - variance)
                consistency_scores.append(consistency)
            
            return np.mean(consistency_scores)
        
        except Exception as e:
            print(f"Error calculating temporal consistency: {e}")
            return 0.5
