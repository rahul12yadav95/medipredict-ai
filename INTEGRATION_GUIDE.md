# MediPredict AI - Integration & Extension Guide

## Backend Integration Points

### 1. Patient Registration Endpoint
```javascript
// POST /api/patients/register
const registerPatient = async (patientData) => {
    const response = await fetch('https://your-backend.com/api/patients/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            fullName: patientData.name,
            age: patientData.age,
            gender: patientData.gender,
            email: patientData.email,
            emergencyContact: patientData.emergencyContact
        })
    });
    return response.json();
};
```

### 2. Prediction Engine Integration
```javascript
// POST /api/predictions/generate
const generatePrediction = async (clinicalData) => {
    const response = await fetch('https://your-backend.com/api/predictions/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            symptoms: clinicalData.symptoms,
            severity: clinicalData.severity,
            vitals: {
                temperature: clinicalData.temperature,
                bloodPressure: clinicalData.bloodPressure,
                heartRate: clinicalData.heartRate,
                bloodSugar: clinicalData.bloodSugar,
                oxygenSaturation: clinicalData.oxygenSat
            },
            patientId: appState.user.id
        })
    });
    return response.json(); // Returns: [{ disease, probability, risk_level, recommendations }]
};
```

### 3. Medical Report Upload & OCR
```javascript
// POST /api/reports/upload
const uploadMedicalReport = async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('patientId', appState.user.id);
    
    const response = await fetch('https://your-backend.com/api/reports/upload', {
        method: 'POST',
        body: formData
    });
    return response.json(); // Returns: { extracted_text, summary, analysis }
};
```

### 4. Doctor Recommendation API
```javascript
// GET /api/specialists/recommend
const getSpecialistRecommendations = async (disease) => {
    const response = await fetch(`https://your-backend.com/api/specialists/recommend?disease=${disease}`);
    return response.json(); // Returns: [{ name, specialty, hospital, distance }]
};
```

### 5. Health Analytics Endpoint
```javascript
// GET /api/patients/:id/analytics
const fetchHealthAnalytics = async (patientId) => {
    const response = await fetch(`https://your-backend.com/api/patients/${patientId}/analytics`);
    return response.json(); // Returns: { trends, predictions_history, stats }
};
```

## ML Model Integration (Python Flask Backend Example)

### Setup Flask Server
```python
from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

# Load trained models
models = {
    'random_forest': joblib.load('models/random_forest.pkl'),
    'logistic_regression': joblib.load('models/logistic_regression.pkl'),
    'decision_tree': joblib.load('models/decision_tree.pkl'),
    'knn': joblib.load('models/knn.pkl')
}

scaler = joblib.load('models/scaler.pkl')

@app.route('/api/predictions/generate', methods=['POST'])
def generate_prediction():
    data = request.json
    
    # Feature engineering
    features = prepare_features(data)
    features_scaled = scaler.transform([features])
    
    # Get predictions from all models
    predictions = {}
    for model_name, model in models.items():
        prob = model.predict_proba(features_scaled)[0]
        predictions[model_name] = {
            'probabilities': prob.tolist(),
            'disease': get_disease_name(np.argmax(prob))
        }
    
    # Ensemble prediction (average probabilities)
    ensemble_pred = np.mean([p['probabilities'] for p in predictions.values()], axis=0)
    
    # Get top 3 diseases
    top_indices = np.argsort(ensemble_pred)[-3:][::-1]
    top_diseases = [
        {
            'disease': get_disease_name(idx),
            'probability': float(ensemble_pred[idx] * 100),
            'risk_level': get_risk_level(ensemble_pred[idx]),
            'recommendations': get_recommendations(get_disease_name(idx))
        }
        for idx in top_indices
    ]
    
    return jsonify({
        'predictions': top_diseases,
        'model_accuracy': 0.94,
        'confidence': float(np.max(ensemble_pred) * 100)
    })

def prepare_features(data):
    """Convert form data to ML features"""
    feature_vector = [
        1 if 'Fever' in data['symptoms'] else 0,
        1 if 'Cough' in data['symptoms'] else 0,
        1 if 'Headache' in data['symptoms'] else 0,
        # ... other features
        float(data['vitals']['temperature']),
        # ... more vital signs
    ]
    return feature_vector

def get_disease_name(index):
    diseases = ['Common Cold', 'Influenza', 'Allergic Rhinitis', 'Pneumonia']
    return diseases[index] if index < len(diseases) else 'Unknown'

def get_risk_level(probability):
    if probability >= 0.7:
        return 'High'
    elif probability >= 0.4:
        return 'Medium'
    else:
        return 'Low'

def get_recommendations(disease):
    recommendations = {
        'Common Cold': ['Rest 7-10 days', 'Stay hydrated', 'Monitor fever'],
        'Influenza': ['Antiviral medication', 'Complete rest', 'Seek immediate care if worsens']
    }
    return recommendations.get(disease, [])

if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

## Database Schema (MongoDB)

### Patients Collection
```javascript
{
    _id: ObjectId,
    fullName: String,
    age: Number,
    gender: String,
    email: String,
    patientId: String,
    bloodGroup: String,
    allergies: [String],
    smokingStatus: String,
    medicalHistory: [String],
    familyHistory: [String],
    createdAt: Date,
    updatedAt: Date
}
```

### Predictions Collection
```javascript
{
    _id: ObjectId,
    patientId: ObjectId,
    symptoms: [String],
    vitals: {
        temperature: Number,
        bloodPressure: String,
        heartRate: Number,
        bloodSugar: Number,
        oxygenSaturation: Number
    },
    predictions: [
        {
            disease: String,
            probability: Number,
            riskLevel: String,
            recommendations: [String]
        }
    ],
    modelUsed: String,
    accuracy: Number,
    timestamp: Date
}
```

### Medical Reports Collection
```javascript
{
    _id: ObjectId,
    patientId: ObjectId,
    fileName: String,
    fileUrl: String,
    extractedText: String,
    summary: String,
    uploadDate: Date,
    analyzed: Boolean
}
```

## Advanced Features to Add

### 1. Telemedicine Consultation Booking
```javascript
// Schedule video consultation with specialist
const bookConsultation = async (specialistId, timeSlot) => {
    const response = await fetch('/api/consultations/book', {
        method: 'POST',
        body: JSON.stringify({ specialistId, timeSlot })
    });
    return response.json();
};
```

### 2. Voice Input for Symptoms
```javascript
// Add browser Speech Recognition API
const startVoiceInput = () => {
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.onresult = (event) => {
        const symptom = event.results[0][0].transcript;
        appState.diagnosticForm.symptoms.push(symptom);
        render();
    };
    recognition.start();
};
```

### 3. PDF Report Generation
```javascript
// Generate downloadable prediction report
const downloadReport = async (predictionId) => {
    const response = await fetch(`/api/reports/generate-pdf?predictionId=${predictionId}`);
    const blob = await response.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'prediction-report.pdf';
    a.click();
};
```

### 4. Dark Mode Toggle
```javascript
// Add persistent dark mode
const toggleDarkMode = () => {
    const isDark = document.documentElement.classList.toggle('dark');
    localStorage.setItem('theme', isDark ? 'dark' : 'light');
};

// Load on app start
if (localStorage.getItem('theme') === 'dark') {
    document.documentElement.classList.add('dark');
}
```

### 5. Multi-language Support (English & Hindi)
```javascript
const translations = {
    en: { 'selectSymptoms': 'Select Symptoms', 'next': 'Next' },
    hi: { 'selectSymptoms': 'लक्षण चुनें', 'next': 'अगला' }
};

const changeLanguage = (lang) => {
    appState.language = lang;
    render();
};
```

### 6. Emergency Alert System
```javascript
const triggerEmergencyAlert = async () => {
    const response = await fetch('/api/emergency/alert', {
        method: 'POST',
        body: JSON.stringify({
            patientId: appState.user.id,
            location: await getPatientLocation(),
            emergencyContacts: appState.user.emergencyContacts
        })
    });
    return response.json();
};
```

## Deployment Guide

### Frontend (Vercel)
```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel --prod
```

### Backend (Render)
```bash
# Push to GitHub
git push origin main

# Connect to Render in dashboard
# Select Python/Flask
# Set start command: gunicorn app:app
```

## Environment Variables
```env
# Backend
MONGODB_URI=mongodb://your-connection-string
JWT_SECRET=your-secret-key
FLASK_ENV=production
CORS_ORIGINS=https://medipredict-ai.vercel.app

# Frontend
REACT_APP_API_URL=https://medipredict-api.render.com
REACT_APP_ML_MODEL_ENDPOINT=/api/predictions/generate
```

## Security Considerations

1. **HIPAA Compliance**
   - Encrypt all patient data in transit (HTTPS/TLS)
   - Encrypt sensitive data at rest (AES-256)
   - Implement role-based access control (RBAC)
   - Maintain detailed audit logs

2. **Authentication**
   - Use JWT tokens with 1-hour expiration
   - Implement refresh token rotation
   - Support 2FA for healthcare providers

3. **Data Privacy**
   - Anonymize data for research/training
   - Implement data retention policies
   - Regular security audits
   - GDPR/CCPA compliance

## Testing Strategy

### Unit Tests (Jest)
```javascript
describe('Prediction Engine', () => {
    test('should generate predictions for valid input', () => {
        const result = generatePrediction(mockData);
        expect(result.predictions.length).toBe(3);
    });
});
```

### Integration Tests
```bash
pytest tests/integration/test_prediction_api.py
```

### Performance Testing
- Load test: 1000 concurrent users
- Prediction latency: < 3 seconds
- API response time: < 500ms

---

**For production deployment, ensure all APIs are secured, monitored, and properly tested.**
