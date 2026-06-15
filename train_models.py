"""
MediPredict AI - Machine Learning Model Training
Trains 4 ML models: Logistic Regression, Decision Tree, Random Forest, KNN
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, roc_auc_score
import pickle
import json
from datetime import datetime

print("=" * 80)
print("MediPredict AI - Machine Learning Model Training")
print("=" * 80)

# ============================================================================
# STEP 1: LOAD DATA
# ============================================================================
print("\n[1/6] Loading training data...")
df = pd.read_csv('training_data.csv')
print(f"✓ Loaded {len(df)} records with {len(df.columns)} features")
print(f"Diseases: {df['Disease'].unique()}")

# ============================================================================
# STEP 2: DATA PREPROCESSING
# ============================================================================
print("\n[2/6] Preprocessing data...")

# Separate features and target
X = df.drop('Disease', axis=1)
y = df['Disease']

# Encode categorical variables
le_gender = LabelEncoder()
X['Gender'] = le_gender.fit_transform(X['Gender'])

# Encode target variable
le_disease = LabelEncoder()
y_encoded = le_disease.fit_transform(y)

print(f"✓ Features: {list(X.columns)}")
print(f"✓ Target classes: {list(le_disease.classes_)}")
print(f"✓ Class distribution: {dict(zip(le_disease.classes_, np.bincount(y_encoded)))}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"✓ Training set: {len(X_train)} samples")
print(f"✓ Test set: {len(X_test)} samples")

# ============================================================================
# STEP 3: TRAIN MODELS
# ============================================================================
print("\n[3/6] Training ML models...")

models = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
    'Decision Tree': DecisionTreeClassifier(random_state=42, max_depth=10),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10),
    'KNN': KNeighborsClassifier(n_neighbors=5)
}

trained_models = {}
model_metrics = {}

for model_name, model in models.items():
    print(f"\n  Training {model_name}...")
    
    # Train model
    model.fit(X_train_scaled, y_train)
    trained_models[model_name] = model
    
    # Make predictions
    y_pred_train = model.predict(X_train_scaled)
    y_pred_test = model.predict(X_test_scaled)
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred_test)
    precision = precision_score(y_test, y_pred_test, average='weighted', zero_division=0)
    recall = recall_score(y_test, y_pred_test, average='weighted', zero_division=0)
    f1 = f1_score(y_test, y_pred_test, average='weighted', zero_division=0)
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5)
    
    model_metrics[model_name] = {
        'accuracy': float(accuracy),
        'precision': float(precision),
        'recall': float(recall),
        'f1_score': float(f1),
        'cv_mean': float(cv_scores.mean()),
        'cv_std': float(cv_scores.std())
    }
    
    print(f"    ✓ Accuracy: {accuracy:.4f}")
    print(f"    ✓ Precision: {precision:.4f}")
    print(f"    ✓ Recall: {recall:.4f}")
    print(f"    ✓ F1 Score: {f1:.4f}")
    print(f"    ✓ CV Mean: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")

# ============================================================================
# STEP 4: FEATURE IMPORTANCE
# ============================================================================
print("\n[4/6] Calculating feature importance...")

feature_names = list(X.columns)

# Random Forest feature importance
rf_model = trained_models['Random Forest']
feature_importance = rf_model.feature_importances_
feature_importance_dict = dict(zip(feature_names, feature_importance))
sorted_features = sorted(feature_importance_dict.items(), key=lambda x: x[1], reverse=True)

print("\nTop 10 Most Important Features:")
for i, (feature, importance) in enumerate(sorted_features[:10], 1):
    print(f"  {i}. {feature}: {importance:.4f}")

# ============================================================================
# STEP 5: SAVE MODELS
# ============================================================================
print("\n[5/6] Saving trained models...")

# Save trained models
for model_name, model in trained_models.items():
    filename = f'model_{model_name.lower().replace(" ", "_")}.pkl'
    with open(filename, 'wb') as f:
        pickle.dump(model, f)
    print(f"  ✓ Saved {filename}")

# Save scaler
with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)
print(f"  ✓ Saved scaler.pkl")

# Save label encoders
with open('label_encoder_disease.pkl', 'wb') as f:
    pickle.dump(le_disease, f)
print(f"  ✓ Saved label_encoder_disease.pkl")

with open('label_encoder_gender.pkl', 'wb') as f:
    pickle.dump(le_gender, f)
print(f"  ✓ Saved label_encoder_gender.pkl")

# ============================================================================
# STEP 6: SAVE METADATA
# ============================================================================
print("\n[6/6] Saving metadata and metrics...")

metadata = {
    'training_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    'training_samples': len(X_train),
    'test_samples': len(X_test),
    'features': feature_names,
    'diseases': list(le_disease.classes_),
    'model_metrics': model_metrics,
    'feature_importance': {name: float(importance) for name, importance in sorted_features},
    'best_model': max(model_metrics.items(), key=lambda x: x[1]['accuracy'])[0]
}

with open('model_metadata.json', 'w') as f:
    json.dump(metadata, f, indent=2)
print(f"  ✓ Saved model_metadata.json")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("TRAINING COMPLETE! ✓")
print("=" * 80)

print("\n📊 Model Performance Summary:")
print("-" * 80)
print(f"{'Model':<25} {'Accuracy':<12} {'Precision':<12} {'Recall':<12} {'F1 Score':<12}")
print("-" * 80)

for model_name, metrics in model_metrics.items():
    print(f"{model_name:<25} {metrics['accuracy']:<12.4f} {metrics['precision']:<12.4f} {metrics['recall']:<12.4f} {metrics['f1_score']:<12.4f}")

print("-" * 80)

best_model = metadata['best_model']
print(f"\n🏆 Best Model: {best_model}")
print(f"   Accuracy: {model_metrics[best_model]['accuracy']:.4f}")

print("\n📁 Files Created:")
print("  • model_logistic_regression.pkl")
print("  • model_decision_tree.pkl")
print("  • model_random_forest.pkl")
print("  • model_knn.pkl")
print("  • scaler.pkl")
print("  • label_encoder_disease.pkl")
print("  • label_encoder_gender.pkl")
print("  • model_metadata.json")

print("\n✅ Ready for Flask API deployment!")
print("=" * 80)
