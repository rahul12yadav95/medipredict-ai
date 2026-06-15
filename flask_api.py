"""
MediPredict AI - Flask REST API
Serves predictions from trained ML models
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import json
import numpy as np
from datetime import datetime
import traceback

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# ============================================================================
# LOAD TRAINED MODELS AND PREPROCESSORS
# ============================================================================

print("Loading trained models...")

try:
    # Load models
    with open('model_logistic_regression.pkl', 'rb') as f:
        model_lr = pickle.load(f)
    
    with open('model_decision_tree.pkl', 'rb') as f:
        model_dt = pickle.load(f)
    
    with open('model_random_forest.pkl', 'rb') as f:
        model_rf = pickle.load(f)
    
    with open('model_knn.pkl', 'rb') as f:
        model_knn = pickle.load(f)
    
    # Load preprocessors
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    
    with open('label_encoder_disease.pkl', 'rb') as f:
        le_disease = pickle.load(f)
    
    with open('label_encoder_gender.pkl', 'rb') as f:
        le_gender = pickle.load(f)
    
    # Load metadata
    with open('model_metadata.json', 'r') as f:
        metadata = json.load(f)
    
    print("✓ All models and preprocessors loaded successfully!")
    print(f"✓ Diseases: {metadata['diseases']}")
    print(f"✓ Features: {len(metadata['features'])}")
    
except Exception as e:
    print(f"ERROR: Could not load models! {str(e)}")
    print("Make sure you've run train_models.py first")
    exit(1)

models = {
    'Logistic Regression': model_lr,
    'Decision Tree': model_dt,
    'Random Forest': model_rf,
    'KNN': model_knn
}

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def prepare_input(data):
    """
    Prepare input data for model prediction
    Convert to proper format and scale
    """
    try:
        # Create feature array in correct order
        feature_names = metadata['features']
        feature_values = []
        
        for feature in feature_names:
            if feature == 'Gender':
                # Encode gender
                value = le_gender.transform([data[feature]])[0]
            else:
                # Numeric features
                value = float(data[feature])
            feature_values.append(value)
        
        # Convert to numpy array
        X = np.array(feature_values).reshape(1, -1)
        
        # Scale features
        X_scaled = scaler.transform(X)
        
        return X_scaled, None
    
    except Exception as e:
        return None, str(e)

def get_prediction_risk(probability):
    """Classify probability into risk levels"""
    if probability >= 0.7:
        return "High", "#ba1a1a"  # Red
    elif probability >= 0.4:
        return "Medium", "#f0a700"  # Yellow
    else:
        return "Low", "#00b341"  # Green

# ============================================================================
# API ROUTES
# ============================================================================

@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'success',
        'message': 'MediPredict AI API is running',
        'version': '1.0',
        'diseases': metadata['diseases'],
        'models': list(models.keys())
    }), 200

@app.route('/api/models', methods=['GET'])
def get_models():
    """Get model performance metrics"""
    return jsonify({
        'status': 'success',
        'models': metadata['model_metrics'],
        'best_model': metadata['best_model'],
        'feature_importance': dict(list(metadata['feature_importance'].items())[:10])
    }), 200

@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Main prediction endpoint
    
    Expected input JSON:
    {
        "age": 35,
        "gender": "Male",
        "temperature": 99.5,
        "blood_pressure_systolic": 120,
        "blood_pressure_diastolic": 80,
        "heart_rate": 88,
        "blood_sugar": 105,
        "o2_saturation": 96,
        "fever": 1,
        "cough": 1,
        "headache": 1,
        ... (other symptoms as 0 or 1)
    }
    """
    
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = metadata['features']
        missing_fields = [f for f in required_fields if f not in data]
        
        if missing_fields:
            return jsonify({
                'status': 'error',
                'message': f'Missing required fields: {missing_fields}'
            }), 400
        
        # Prepare input
        X_scaled, error = prepare_input(data)
        if error:
            return jsonify({
                'status': 'error',
                'message': f'Invalid input data: {error}'
            }), 400
        
        # Get predictions from all models
        predictions = {}
        all_probabilities = []
        
        for model_name, model in models.items():
            # Get prediction and probability
            y_pred = model.predict(X_scaled)[0]
            y_proba = model.predict_proba(X_scaled)[0]
            
            # Get disease name and confidence
            disease_name = le_disease.classes_[y_pred]
            confidence = float(np.max(y_proba))
            
            predictions[model_name] = {
                'disease': disease_name,
                'confidence': confidence,
                'probabilities': {
                    le_disease.classes_[i]: float(prob)
                    for i, prob in enumerate(y_proba)
                }
            }
            all_probabilities.append(y_proba)
        
        # Ensemble prediction (average probabilities)
        ensemble_proba = np.mean(all_probabilities, axis=0)
        ensemble_pred_idx = np.argmax(ensemble_proba)
        ensemble_disease = le_disease.classes_[ensemble_pred_idx]
        ensemble_confidence = float(ensemble_proba[ensemble_pred_idx])
        
        # Get top 3 predictions
        top_3_indices = np.argsort(ensemble_proba)[-3:][::-1]
        top_3_predictions = []
        
        for idx in top_3_indices:
            disease = le_disease.classes_[idx]
            probability = float(ensemble_proba[idx])
            risk_level, risk_color = get_prediction_risk(probability)
            
            top_3_predictions.append({
                'disease': disease,
                'probability': round(probability * 100, 2),
                'confidence': round(probability * 100, 2),
                'risk_level': risk_level,
                'risk_color': risk_color
            })
        
        # Build response
        response = {
            'status': 'success',
            'timestamp': datetime.now().isoformat(),
            'ensemble_prediction': {
                'disease': ensemble_disease,
                'confidence': round(ensemble_confidence * 100, 2),
                'risk_level': get_prediction_risk(ensemble_confidence)[0]
            },
            'top_3_predictions': top_3_predictions,
            'individual_model_predictions': {
                model_name: {
                    'disease': pred['disease'],
                    'confidence': round(pred['confidence'] * 100, 2)
                }
                for model_name, pred in predictions.items()
            },
            'model_metrics': metadata['model_metrics']
        }
        
        return jsonify(response), 200
    
    except Exception as e:
        print(f"ERROR in /api/predict: {str(e)}")
        print(traceback.format_exc())
        
        return jsonify({
            'status': 'error',
            'message': f'Prediction error: {str(e)}',
            'traceback': traceback.format_exc()
        }), 500

@app.route('/api/validate', methods=['POST'])
def validate():
    """Validate input data format"""
    try:
        data = request.get_json()
        required_fields = metadata['features']
        
        missing = [f for f in required_fields if f not in data]
        invalid = []
        
        for field in required_fields:
            if field in data:
                try:
                    if field == 'Gender':
                        if data[field] not in ['Male', 'Female', 'Other']:
                            invalid.append(f"{field}: must be 'Male', 'Female', or 'Other'")
                    else:
                        float(data[field])
                except:
                    invalid.append(f"{field}: invalid value")
        
        if missing or invalid:
            return jsonify({
                'status': 'invalid',
                'missing_fields': missing,
                'invalid_fields': invalid
            }), 400
        
        return jsonify({
            'status': 'valid',
            'message': 'All input data is valid'
        }), 200
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/info', methods=['GET'])
def get_info():
    """Get detailed API information"""
    return jsonify({
        'status': 'success',
        'api_name': 'MediPredict AI',
        'version': '1.0',
        'training_date': metadata['training_date'],
        'total_samples': metadata['training_samples'] + metadata['test_samples'],
        'training_samples': metadata['training_samples'],
        'test_samples': metadata['test_samples'],
        'diseases': metadata['diseases'],
        'features': metadata['features'],
        'num_features': len(metadata['features']),
        'available_models': list(models.keys()),
        'best_model': metadata['best_model'],
        'endpoints': {
            'GET /': 'Health check',
            'GET /api/models': 'Get model metrics',
            'GET /api/info': 'Get API information',
            'POST /api/predict': 'Make disease prediction',
            'POST /api/validate': 'Validate input data'
        }
    }), 200

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'status': 'error', 'message': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'status': 'error', 'message': 'Internal server error'}), 500

# ============================================================================
# RUN SERVER
# ============================================================================

if __name__ == '__main__':
    print("\n" + "=" * 80)
    print("🚀 MediPredict AI - Flask REST API Server")
    print("=" * 80)
    print("\n✓ Starting server...")
    print("✓ Server running on: http://localhost:5000")
    print("✓ API Documentation:")
    print("  - GET  http://localhost:5000/api/info")
    print("  - GET  http://localhost:5000/api/models")
    print("  - POST http://localhost:5000/api/predict")
    print("\n" + "=" * 80 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
