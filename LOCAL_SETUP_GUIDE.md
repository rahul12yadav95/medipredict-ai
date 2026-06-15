# 🚀 MediPredict AI - Local Setup Guide (Step-by-Step)

## ❓ First, Let's Clarify

**What you have:**
- ✅ **Editable HTML App** (JavaScript/HTML/CSS - NOT Java)
- ✅ **Python ML System** (Real machine learning models)

**Which one to use?**
- **HTML App:** Just open in browser, no setup needed ✨
- **Python ML System:** Requires Python installed, more advanced

---

## 📋 OPTION 1: Run the Editable HTML App (EASIEST) ⭐

### **⏱️ Time: 2 minutes | Difficulty: Easy | Requirements: Browser only**

### **Step 1: Download the File**
1. Go to outputs folder (from the files I provided)
2. Find: `MediPredict_AI_Editable_Development.html`
3. Click the download icon or right-click → Download
4. Save it to a folder (like `Desktop` or `Documents`)

### **Step 2: Open the File**
**Windows:**
1. Open File Explorer
2. Navigate to where you saved the file
3. **Double-click** `MediPredict_AI_Editable_Development.html`
4. It opens in your default browser automatically ✨

**Mac:**
1. Open Finder
2. Navigate to the file
3. **Double-click** it
4. It opens in Safari/Chrome ✨

**Linux:**
1. Open file manager
2. Right-click the file
3. Select "Open with" → Choose your browser
4. Or use terminal: `firefox MediPredict_AI_Editable_Development.html`

### **Step 3: You See the App!**
```
Left side:  Code editor with your HTML/CSS/JavaScript
Right side: Live preview of the app
```

### **Step 4: Edit and Customize**
1. **Find what you want to change** (e.g., "Primary Blue")
2. **Edit the code** on the left side
3. **Watch it update** on the right side INSTANTLY
4. **No refresh needed!** Changes appear live

### **Step 5: Copy Your Code**
1. Click **Copy Code** button
2. Open Notepad (Windows) or TextEdit (Mac)
3. Paste the code
4. Save as `my-app.html`
5. Now you have your own version!

---

## 🐍 OPTION 2: Run the Python ML System (ADVANCED)

### **⏱️ Time: 15 minutes | Difficulty: Medium | Requirements: Python**

### **Prerequisites:**
You need **Python 3.8+** installed

**Check if Python is installed:**

**Windows:**
1. Press `Windows Key + R`
2. Type: `cmd`
3. Type: `python --version`
4. If you see version number → ✅ You have Python
5. If not → Download from python.org

**Mac:**
1. Open Terminal (Cmd + Space, type "Terminal")
2. Type: `python3 --version`
3. If you see version number → ✅ You have Python
4. If not → Download from python.org

**Linux:**
```bash
python3 --version
```

### **Step 1: Download All Files**
From the outputs folder, download these files to a new folder:
```
my_ml_project/
├── training_data.csv
├── train_models.py
├── flask_api.py
├── web_frontend.html
├── requirements.txt
└── (empty folders for models will be created)
```

### **Step 2: Open Terminal/Command Prompt**

**Windows:**
- Press `Windows Key + R`
- Type: `cmd`
- Press Enter

**Mac:**
- Press `Cmd + Space`
- Type: `Terminal`
- Press Enter

**Linux:**
- Press `Ctrl + Alt + T`

### **Step 3: Navigate to Your Project Folder**

**Windows:**
```
C:\Users\YourName> cd Desktop\my_ml_project
```

**Mac:**
```
$ cd ~/Desktop/my_ml_project
```

**Linux:**
```
$ cd ~/Desktop/my_ml_project
```

### **Step 4: Install Python Dependencies**

Copy and paste this command:

**Windows:**
```
pip install -r requirements.txt
```

**Mac/Linux:**
```
pip3 install -r requirements.txt
```

**What it does:**
- Downloads Flask (web server)
- Downloads scikit-learn (ML library)
- Downloads pandas & numpy (data processing)
- Takes ~3-5 minutes

**You'll see:**
```
Successfully installed Flask-2.3.2
Successfully installed scikit-learn-1.3.0
...
```

### **Step 5: Train the ML Models**

Run this command:

**Windows:**
```
python train_models.py
```

**Mac/Linux:**
```
python3 train_models.py
```

**What happens:**
```
================================================================================
MediPredict AI - Machine Learning Model Training
================================================================================

[1/6] Loading training data...
✓ Loaded 46 records with 23 features

[2/6] Preprocessing data...
✓ Features: ['Age', 'Gender', 'Temperature', ...]

[3/6] Training ML models...
  Training Logistic Regression...
    ✓ Accuracy: 0.9000
    ✓ Precision: 0.8765
    ...

[4/6] Calculating feature importance...
[5/6] Saving trained models...
[6/6] Saving metadata...

TRAINING COMPLETE! ✓
```

**New files created:**
```
✓ model_logistic_regression.pkl
✓ model_decision_tree.pkl
✓ model_random_forest.pkl
✓ model_knn.pkl
✓ scaler.pkl
✓ model_metadata.json
```

### **Step 6: Start the Flask Server**

Run this command:

**Windows:**
```
python flask_api.py
```

**Mac/Linux:**
```
python3 flask_api.py
```

**What you see:**
```
================================================================================
🚀 MediPredict AI - Flask REST API Server
================================================================================

✓ Starting server...
✓ Server running on: http://localhost:5000
✓ API Documentation:
  - GET  http://localhost:5000/api/info
  - GET  http://localhost:5000/api/models
  - POST http://localhost:5000/api/predict

================================================================================
```

**Keep this running!** (Don't close the terminal)

### **Step 7: Open the Web Frontend**

**In a NEW terminal/browser tab:**

1. Find `web_frontend.html` in your project folder
2. Double-click it to open in browser
3. **Status should show: 🟢 Connected**

### **Step 8: Use the App!**

1. Click **"Start Prediction"**
2. Enter patient data:
   - Age: 35
   - Gender: Male
   - Temperature: 99.5°F
   - Symptoms: Check "Fever", "Cough"
   - Other vitals: Fill in numbers
3. Click **"🔬 Predict Disease"**
4. See results from ALL 4 ML models! 🎉

---

## 🐛 Troubleshooting

### **Problem 1: "Python not found"**
**Solution:**
1. Download Python from python.org
2. **IMPORTANT:** Check "Add Python to PATH" during installation
3. Restart computer
4. Try again

### **Problem 2: "Flask API offline" (red dot)**
**Solution:**
1. Make sure Flask server is running (Step 6)
2. Terminal should say "running on http://localhost:5000"
3. If closed, run `python3 flask_api.py` again
4. Refresh browser

### **Problem 3: "ModuleNotFoundError: No module named 'flask'"**
**Solution:**
1. Open terminal in your project folder
2. Run: `pip install Flask flask-cors scikit-learn pandas numpy`
3. Try again

### **Problem 4: "Port 5000 already in use"**
**Solution:**
1. Close other Flask servers running
2. Or use different port: Edit `flask_api.py` line at bottom:
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
   ```
3. Also update web_frontend.html:
   ```javascript
   const API_URL = 'http://localhost:5001';  // Change 5000 to 5001
   ```

### **Problem 5: "CSV file not found"**
**Solution:**
1. Make sure `training_data.csv` is in the same folder as scripts
2. Check filename spelling

---

## 📁 Project Structure (What Each File Does)

```
my_ml_project/
│
├── training_data.csv
│   └── 46 patient records with symptoms & diagnoses
│   └── Used to train the ML models
│
├── train_models.py
│   └── Reads training_data.csv
│   └── Trains 4 ML models (Logistic Reg, Decision Tree, Random Forest, KNN)
│   └── Saves trained models as .pkl files
│   └── Saves model metrics as JSON
│
├── flask_api.py
│   └── Runs as REST API server
│   └── Loads saved ML models
│   └── Accepts patient data from web frontend
│   └── Returns disease predictions
│   └── Runs on http://localhost:5000
│
├── web_frontend.html
│   └── Patient input form (symptoms, vitals)
│   └── Calls Flask API
│   └── Displays predictions from all 4 models
│   └── Shows confidence scores & metrics
│
├── requirements.txt
│   └── List of Python packages needed
│   └── Used by: pip install -r requirements.txt
│
└── Saved Models (created after training):
    ├── model_logistic_regression.pkl
    ├── model_decision_tree.pkl
    ├── model_random_forest.pkl
    ├── model_knn.pkl
    ├── scaler.pkl
    └── model_metadata.json
```

---

## 🔄 Workflow Diagram

```
Training Phase:
training_data.csv → train_models.py → Saves 4 ML Models

Prediction Phase:
Patient Input (web_frontend.html)
         ↓
    Sends to API
         ↓
    flask_api.py (loads models)
         ↓
    Process features
         ↓
    Predict with all 4 models
         ↓
    Ensemble voting
         ↓
    Return confidence scores
         ↓
    Display on web frontend
```

---

## 📊 Testing the System

### **Test 1: Check API is working**
Open browser and go to:
```
http://localhost:5000/api/info
```
You should see JSON with model information

### **Test 2: Manual prediction via terminal**

**Windows:**
```
curl -X POST http://localhost:5000/api/predict -H "Content-Type: application/json" -d "{\"Age\": 35, \"Gender\": \"Male\", \"Temperature\": 99.5, \"Fever\": 1}"
```

**Mac/Linux:**
```
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"Age": 35, "Gender": "Male", "Temperature": 99.5, "Fever": 1}'
```

---

## 💾 How to Save Your Changes

### **To Save Modified HTML App:**
1. Click "Copy Code" button in editor
2. Open Notepad/TextEdit
3. Paste code
4. Save as `my_app.html`
5. Double-click to use your version

### **To Save Modified Python Project:**
```bash
# Back up your models
cp model_*.pkl backup_models/

# Make changes to train_models.py or flask_api.py
# Then retrain:
python3 train_models.py

# Restart Flask:
python3 flask_api.py
```

---

## 🚀 Deploying to Web (Optional)

### **Deploy Flask API:**
1. Sign up at render.com
2. Create new Python service
3. Connect GitHub repo
4. Set start command: `python flask_api.py`
5. Get public URL

### **Deploy Web Frontend:**
1. Sign up at vercel.com
2. Upload `web_frontend.html`
3. Update API_URL to your Render URL
4. Get live link

---

## ✅ Final Checklist

Before presenting to judges:

- [ ] Downloaded all files
- [ ] Can open HTML app in browser
- [ ] Can edit and see changes
- [ ] Installed Python
- [ ] Installed packages (requirements.txt)
- [ ] Trained models (python train_models.py)
- [ ] Flask server running (python flask_api.py)
- [ ] Web frontend shows "🟢 Connected"
- [ ] Can make predictions
- [ ] All 4 models show results
- [ ] Confidence scores visible

---

## 🎯 Quick Start (Copy-Paste Commands)

**For HTML App:** Just download and double-click! ✨

**For Python ML System:**

### Windows:
```bash
# 1. Install Python packages
pip install -r requirements.txt

# 2. Train models
python train_models.py

# 3. Start Flask server (in terminal 1)
python flask_api.py

# 4. In terminal 2, or browser, open web_frontend.html
```

### Mac/Linux:
```bash
# 1. Install Python packages
pip3 install -r requirements.txt

# 2. Train models
python3 train_models.py

# 3. Start Flask server (in terminal 1)
python3 flask_api.py

# 4. In browser, open web_frontend.html
```

---

## 📞 If You Get Stuck

**Check these in order:**

1. Is Python installed? → `python --version`
2. Are dependencies installed? → `pip show flask`
3. Is Flask running? → Terminal shows "running on http://localhost:5000"
4. Is frontend showing "🟢 Connected"? → Yes/No
5. Did you train models? → Look for `.pkl` files
6. Is everything in same folder? → All files in one project folder

---

**You're ready!** 🎉

Choose:
- **Option 1** (HTML) → Fastest, no setup
- **Option 2** (Python ML) → Real machine learning, more impressive

Good luck with your NTCC project! 🚀
