import re
import random
from datetime import datetime

class AutismChatbot:
    def __init__(self):
        self.conversation_history = []
        self.user_context = {}
        self.responses = {
            'greeting': [
                "Hello! I'm here to help you with autism detection and support. How can I assist you today?",
                "Hi there! I'm your autism detection assistant. What would you like to know?",
                "Welcome! I can help you understand autism detection and provide guidance. What's on your mind?"
            ],
            'autism_info': [
                "Autism Spectrum Disorder (ASD) is a developmental condition that affects communication, social interaction, and behavior. Early detection is crucial for effective intervention.",
                "ASD is characterized by challenges in social communication and restricted, repetitive behaviors. Each person with autism is unique with different strengths and challenges.",
                "Autism is a spectrum disorder, meaning symptoms can range from mild to severe. Early diagnosis and intervention can significantly improve outcomes."
            ],
            'symptoms': [
                "Common autism symptoms include: difficulty with social interactions, delayed speech development, repetitive behaviors, sensory sensitivities, and challenges with eye contact.",
                "Key signs to watch for: limited eye contact, delayed language skills, repetitive movements, intense focus on specific interests, and difficulty understanding social cues.",
                "Early signs may include: not responding to name, avoiding eye contact, delayed speech, repetitive behaviors, and unusual reactions to sensory input."
            ],
            'screening': [
                "I can help you with autism screening through questionnaires and image analysis. Would you like to start a screening assessment?",
                "Our screening tools include behavioral questionnaires and facial expression analysis. Which would you prefer to try?",
                "We offer both text-based screening and image-based detection. Both methods can provide valuable insights for early detection."
            ],
            'recommendations': [
                "Based on screening results, I can provide personalized recommendations for next steps, including professional consultation and intervention strategies.",
                "Recommendations may include: scheduling with a developmental pediatrician, early intervention services, or specific therapeutic approaches.",
                "I'll suggest appropriate interventions based on risk level, from monitoring to immediate professional evaluation."
            ],
            'support': [
                "There are many resources available: early intervention programs, support groups, educational services, and specialized therapies like ABA.",
                "Support options include: speech therapy, occupational therapy, behavioral therapy, and family support programs.",
                "Connect with autism organizations, find local support groups, and work with healthcare providers to create a comprehensive support plan."
            ],
            'unknown': [
                "I'm not sure I understand. Could you rephrase that or ask about autism detection, symptoms, screening, or support?",
                "I'm here to help with autism-related questions. Try asking about symptoms, screening, or getting support.",
                "Let me help you with autism detection and support. What specific information are you looking for?"
            ]
        }
        
        self.keywords = {
            'greeting': ['hello', 'hi', 'hey', 'start', 'begin'],
            'autism_info': ['autism', 'asd', 'what is', 'definition', 'explain'],
            'symptoms': ['symptoms', 'signs', 'indicators', 'warning', 'red flags'],
            'screening': ['screen', 'test', 'assessment', 'check', 'evaluate'],
            'recommendations': ['recommend', 'suggest', 'next steps', 'what to do', 'help'],
            'support': ['support', 'help', 'resources', 'therapy', 'treatment', 'intervention']
        }
    
    def get_response(self, message):
        """Generate appropriate response based on user message"""
        try:
            # Store conversation
            self.conversation_history.append({
                'user_message': message,
                'timestamp': datetime.now().isoformat()
            })
            
            # Analyze message intent
            intent = self.analyze_intent(message.lower())
            
            # Generate response
            response = self.generate_response(intent, message)
            
            # Store bot response
            self.conversation_history[-1]['bot_response'] = response
            
            return response
        
        except Exception as e:
            print(f"Error generating response: {e}")
            return "I'm having trouble processing your request. Please try again."
    
    def analyze_intent(self, message):
        """Analyze user intent from message"""
        for intent, keywords in self.keywords.items():
            for keyword in keywords:
                if keyword in message:
                    return intent
        
        return 'unknown'
    
    def generate_response(self, intent, original_message):
        """Generate contextual response based on intent"""
        if intent == 'greeting':
            return random.choice(self.responses['greeting'])
        
        elif intent == 'autism_info':
            return random.choice(self.responses['autism_info'])
        
        elif intent == 'symptoms':
            return random.choice(self.responses['symptoms'])
        
        elif intent == 'screening':
            return random.choice(self.responses['screening'])
        
        elif intent == 'recommendations':
            return self.get_personalized_recommendations(original_message)
        
        elif intent == 'support':
            return random.choice(self.responses['support'])
        
        else:
            return random.choice(self.responses['unknown'])
    
    def get_personalized_recommendations(self, message):
        """Generate personalized recommendations based on context"""
        # Extract risk level from message if mentioned
        risk_level = self.extract_risk_level(message)
        
        if risk_level == 'high':
            return """Based on high-risk indicators, I recommend:
1. **Immediate Action**: Schedule consultation with autism specialist
2. **Early Intervention**: Begin early intervention program
3. **Comprehensive Evaluation**: Complete developmental assessment
4. **Support Plan**: Develop individualized support strategy
5. **Family Resources**: Connect with autism support organizations

Would you like me to help you find local specialists or resources?"""
        
        elif risk_level == 'medium':
            return """For medium-risk indicators, consider:
1. **Professional Consultation**: Schedule with developmental pediatrician
2. **Monitoring**: Track developmental milestones closely
3. **Early Intervention**: Consider preventive services
4. **Educational Support**: Explore early childhood programs
5. **Family Guidance**: Learn about autism-friendly strategies

Would you like to start a screening assessment to get more specific guidance?"""
        
        else:
            return """For general autism awareness and support:
1. **Education**: Learn about autism spectrum disorder
2. **Monitoring**: Track developmental milestones
3. **Resources**: Explore local support services
4. **Community**: Connect with autism organizations
5. **Professional Guidance**: Consult with healthcare providers

Would you like to learn more about specific aspects of autism detection?"""
    
    def extract_risk_level(self, message):
        """Extract risk level from message"""
        message_lower = message.lower()
        
        if any(word in message_lower for word in ['high', 'severe', 'strong', 'clear']):
            return 'high'
        elif any(word in message_lower for word in ['medium', 'moderate', 'some', 'mild']):
            return 'medium'
        else:
            return 'low'
    
    def get_screening_guidance(self):
        """Provide guidance for screening process"""
        return """Here's how our screening works:

**Text-Based Screening:**
- Complete behavioral questionnaire
- Answer questions about social interaction, communication, and behaviors
- Receive instant risk assessment and recommendations

**Image-Based Detection:**
- Upload photos for facial expression analysis
- Analyze gaze patterns and eye contact
- Evaluate attention focus and engagement

**Results Include:**
- Risk level assessment (Low/Medium/High)
- Confidence score
- Personalized recommendations
- Next steps guidance

Would you like to start with text-based screening or image analysis?"""
    
    def get_intervention_suggestions(self, age_group='child'):
        """Provide age-appropriate intervention suggestions"""
        if age_group == 'toddler':
            return """For toddlers (1-3 years):
1. **Early Intervention Services**: Contact local early intervention program
2. **Speech Therapy**: Address communication delays
3. **Occupational Therapy**: Improve motor skills and sensory processing
4. **Play Therapy**: Develop social and communication skills
5. **Family Training**: Learn strategies for home support

**Key Focus Areas:**
- Communication development
- Social interaction skills
- Sensory integration
- Motor skill development
- Family support and education"""
        
        elif age_group == 'preschool':
            return """For preschoolers (3-5 years):
1. **Preschool Programs**: Specialized early childhood education
2. **Applied Behavior Analysis (ABA)**: Evidence-based behavioral therapy
3. **Speech and Language Therapy**: Improve communication skills
4. **Social Skills Groups**: Peer interaction opportunities
5. **Sensory Integration Therapy**: Address sensory sensitivities

**Educational Focus:**
- Pre-academic skills
- Social communication
- Behavioral regulation
- Independence skills
- Family-school collaboration"""
        
        else:
            return """For school-age children:
1. **Individualized Education Plan (IEP)**: Specialized educational support
2. **Behavioral Therapy**: ABA and other evidence-based approaches
3. **Social Skills Training**: Structured social development programs
4. **Sensory Therapy**: Occupational therapy for sensory needs
5. **Family Support**: Parent training and support groups

**Support Areas:**
- Academic accommodations
- Social skills development
- Behavioral support
- Sensory accommodations
- Family-school partnership"""
    
    def get_resource_links(self):
        """Provide helpful resource links"""
        return """**Autism Resources and Organizations:**

**National Organizations:**
- Autism Society of America: www.autism-society.org
- Autism Speaks: www.autismspeaks.org
- National Autism Association: nationalautismassociation.org

**Professional Organizations:**
- American Academy of Pediatrics: www.aap.org
- American Academy of Child and Adolescent Psychiatry: www.aacap.org

**Educational Resources:**
- Centers for Disease Control (CDC): www.cdc.gov/ncbddd/autism
- National Institute of Mental Health: www.nimh.nih.gov

**Support and Advocacy:**
- Autism Self Advocacy Network: autisticadvocacy.org
- Organization for Autism Research: researchautism.org

**Local Resources:**
- Contact your state's early intervention program
- Connect with local autism support groups
- Find developmental pediatricians in your area

Would you like help finding specific resources in your area?"""
    
    def get_conversation_summary(self):
        """Provide summary of conversation"""
        if not self.conversation_history:
            return "No conversation history available."
        
        topics_discussed = []
        for entry in self.conversation_history:
            intent = self.analyze_intent(entry['user_message'].lower())
            if intent not in topics_discussed:
                topics_discussed.append(intent)
        
        summary = f"Topics discussed: {', '.join(topics_discussed)}"
        summary += f"\nTotal messages: {len(self.conversation_history)}"
        
        return summary 