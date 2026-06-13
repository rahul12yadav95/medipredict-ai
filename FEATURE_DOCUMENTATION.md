# MediPredict AI - Complete Feature Documentation

## 📱 Application Architecture

### Frontend Structure
- **Single-Page Application (SPA)** built with vanilla JavaScript
- **State Management** through centralized `appState` object
- **Component Rendering** via dynamic function composition
- **Responsive Design** with Tailwind CSS utilities
- **Design System** aligned with Medical Blue palette and Clinical Intelligence guidelines

### Technology Stack
- **Frontend**: HTML5, CSS3 (Tailwind), Vanilla JavaScript
- **Design**: Inter typography, Material Design icons, glassmorphism cards
- **Styling**: CSS variables, custom animations, focus states
- **Responsiveness**: Mobile-first approach with breakpoints at 768px

---

## 🎨 Screen-by-Screen Guide

### 1. **Landing Page** (`/`)
The hero section introduces MediPredict AI with compelling value proposition.

**Key Sections:**
- **Hero Section**: Large headline "Your Health, Predicted by AI" with gradient background
- **Statistics Card**: Displays 94% accuracy, 5,000+ records, 4 ML models
- **CTA Buttons**: "Get Started" (primary) and "View Research" (secondary)
- **Features Grid**: 3 cards highlighting AI Diagnostics, Analytics, and Security

**User Journey:**
1. Landing page auto-renders on app load
2. Click "Get Started" → Navigate to registration
3. Click "View Research" → Jump to Research Dashboard

**Design Notes:**
- Gradient accent using primary-to-secondary colors
- Card-based information hierarchy
- Accessible color contrast ratios
- Touch-friendly button targets (48px minimum)

---

### 2. **Patient Registration** (`/register`)
Collects basic patient demographic information.

**Form Fields:**
- Full Name (text input, required)
- Age (number input, required)
- Gender (dropdown: Male/Female/Other, required)
- Email (email input, required)

**Validation:**
- All fields required before submission
- Email format validation (HTML5)
- Age range validation (typically 1-120)

**On Submit:**
- Stores user object in `appState.user`
- Saves data to `localStorage` for persistence
- Navigates to Dashboard
- Displays "Welcome back, [Name]" message

**Design Elements:**
- Centered glassmorphism card (max-width: 420px)
- Responsive padding on mobile
- Input focus states with blue border + shadow
- Back button for navigation

---

### 3. **Patient Dashboard** (`/dashboard`)
The main hub showing patient summary and quick access to features.

**Key Sections:**

#### A. Welcome Card
- Personalized greeting with patient name
- Patient ID (MP-8472-X format)
- CTA button to start new prediction
- Emergency status indicator

#### B. Current Vitals Grid (4 columns)
Displays four key health metrics in a 2x2 responsive layout:
- **Body Temperature**: 98.6°F (Normal)
- **Blood Pressure**: 120/80 mmHg (Optimal)
- **Heart Rate**: 72 bpm (Resting)
- **O2 Saturation**: 98% (Healthy)

Each vital shows:
- Icon representing the parameter
- Current value in large font
- Status label with semantic coloring

#### C. Recent Predictions Section
Table of recent diagnostic predictions with:
- Disease name
- Timestamp
- Confidence score (color-coded chip)
- Quick view link

**Responsive Behavior:**
- Desktop: 3-column layout for vitals
- Tablet: 2-column layout
- Mobile: Single column, full width cards

---

### 4. **Diagnostic Prediction Engine** (`/diagnostics`)
Multi-step clinical form to gather patient data for ML prediction.

#### **Step 1: Select Symptoms** (Form Step 1/4)

**Features:**
- Searchable symptom selector
- List of ~10 common symptoms as toggleable chips
- Selected symptoms highlighted with primary color + checkmark
- Search input filters symptoms in real-time

**Available Symptoms:**
- Fever
- Cough
- Headache
- Fatigue
- Nausea
- Shortness of Breath
- Muscle Ache
- Sore Throat
- Body Aches
- Chills

**Validation:**
- At least 1 symptom required to proceed
- Next button disabled if no symptoms selected

**Step Indicator:**
- Shows 4 circles (1-4)
- Current step highlighted in primary blue
- Progress line connects steps
- Labels: Symptoms → Severity → Vitals → Review

#### **Step 2: Severity & Duration** (Form Step 2/4)

**Per-Symptom Cards:**
Each selected symptom displays:
- Symptom name as header
- Three toggle buttons: Mild / Moderate / Severe
- Duration input field (days)

**Severity Selection:**
- Mild: Light green background, low risk indicators
- Moderate: Yellow background, medium risk
- Severe: Red background, high risk alert

**Duration:**
- Number input field
- Placeholder: "Enter duration in days"
- Stored for prediction features

**Validation:**
- All symptoms must have severity selected
- Duration optional but recommended

#### **Step 3: Health Parameters** (Form Step 3/4)

**Grid Layout:** 2x3 on desktop, 1x5 on mobile

**Input Fields:**
1. **Body Temperature** (°F)
   - Placeholder: "98.6"
   - Expected range: 95-105°F
   - Unit indicator: °F

2. **Blood Pressure** (mmHg)
   - Format: "120/80"
   - Placeholder demonstrates format
   - Optional unit display after input

3. **Heart Rate** (bpm)
   - Placeholder: "72"
   - Expected range: 40-120 bpm
   - Unit indicator: bpm

4. **Blood Sugar** (mg/dL)
   - Placeholder: "100"
   - Expected range: 60-200 mg/dL

5. **O2 Saturation** (%)
   - Placeholder: "98"
   - Expected range: 95-100%
   - Unit indicator: %

**Input Validation:**
- Numeric inputs only
- Range checking (optional, with warnings)
- Real-time feedback on invalid values

#### **Step 4: Review & Confirm** (Form Step 4/4)

**Summary Display:**
1. **Selected Symptoms Card**
   - All selected symptoms as blue pill badges
   - Individual removable (optional enhancement)

2. **Vital Signs Summary**
   - 2-column grid on desktop
   - Displays all entered vitals with labels
   - Read-only display (edit button links back to Step 3)

3. **CTA Button**
   - "Generate Prediction" (primary blue)
   - Psychology icon + text
   - Disabled state if missing required fields
   - On click: Calls `generatePrediction()` → navigates to Results page

**Navigation:**
- Back button on all steps (returns to previous step)
- Step numbers clickable for direct jump (optional enhancement)

---

### 5. **Prediction Results** (`/results`)
Displays AI prediction outcomes with recommendations.

**Header Section:**
- Large headline: "Prediction Complete"
- Timestamp: "Analysis generated on Oct 24, 2023, 14:30 EST"
- Two action buttons:
  - "Book Specialist" (primary)
  - "Download PDF" (secondary)

**Top Predicted Conditions Card:**
- AI Insight gradient border (blue→cyan)
- Section header with insights icon
- **Each Disease Result:**
  - Disease name (bold)
  - Medical category (italicized)
  - Left border (red for high risk, yellow for medium, green for low)
  - Risk level chip (color-coded)
  - **Confidence Score:**
    - Horizontal bar chart
    - Percentage label (right-aligned)
    - Color matches risk level

**Three Predictions Shown:**
1. **Common Cold** - 88% (High Risk)
   - Rhinovirus Infection
   
2. **Influenza** - 45% (Medium Risk)
   - Seasonal Strain
   
3. **Allergic Rhinitis** - 12% (Low Risk)
   - Seasonal Allergies

**AI Health Assistant Card:**
- Cyan border highlight (secondary color)
- Smart toy icon
- **About [Disease]** section with explanation text
- **Recommended Next Steps** with individual action items:
  - Hydration: Drink plenty of fluids, particularly water
  - Rest: 8+ hours of sleep
  - Monitor: Seek care if fever exceeds 103°F

**Each Recommendation:**
- Icon + title + description
- Actionable guidance
- Severity-appropriate advice

**Navigation:**
- "New Prediction" button → resets form, goes to diagnostics
- "Back to Dashboard" button → returns to home

---

### 6. **Health Analytics Dashboard** (`/analytics`)
Personal health trend visualization and prediction history.

**Statistics Row (3 cards):**
- **Total Predictions**: 12 (large number)
- **Avg Confidence**: 82% (large number)
- **Last Prediction**: "Today, 14:30" with disease name

**Disease Trend Chart:**
- Line/area chart showing prediction probabilities over last 30 days
- 7 data points with bar visualization
- Hover tooltips (optional)
- Y-axis: 0-100% scale
- Color: Primary blue gradient

**Recent History Table:**
- Rows of recent predictions
- Columns: Disease name | Confidence % (chip)
- Sortable by date or confidence (optional)
- Example data:
  - Cold/Flu Symptoms - 88% (High risk chip)
  - Mild Fever - 62% (Medium risk chip)
  - Fatigue Assessment - 35% (Low risk chip)

**Advanced Features:**
- Export data as CSV (button)
- Print analytics report
- Date range filter
- Metric selector toggle

**Responsive:**
- Chart full-width on mobile
- Table scrollable horizontally on small screens

---

### 7. **Research & Academic Dashboard** (`/research`)
Technical evaluation of ML models for academic presentation.

**Dataset Statistics (4-card grid):**
1. **Clinical Records**: 5,000+ (dataset icon)
2. **ML Models**: 4 (model_training icon)
3. **Validation Accuracy**: 94% (verified icon)
4. **Training Complete**: Sept 2023 (schedule icon)

**Model Performance Comparison:**
Large card with 4 sections (one per model):
- **Random Forest**: Accuracy 94%, Precision 92%, Recall 95%, F1 93%
- **Logistic Regression**: Accuracy 82%, Precision 80%, Recall 85%, F1 82%
- **Decision Tree**: Accuracy 88%, Precision 86%, Recall 89%, F1 87%
- **KNN**: Accuracy 78%, Precision 75%, Recall 79%, F1 77%

**Bar Chart Visualization:**
- 4 bars per model (Accuracy, Precision, Recall, F1)
- Bars rendered as vertical columns
- Height = percentage value
- Color-coded: Primary (Acc), Secondary (Prec), Tertiary (Rec), Secondary-container (F1)
- Legend at bottom

**Feature Importance Section (2-column layout):**

Left Card: **Feature Importance**
- Ranked list of features by importance weight
- Horizontal bar charts
- Weight value on right (0.00-1.00 scale)

Features listed:
1. Fever - 0.85 (highest importance)
2. Fatigue - 0.72
3. Cough - 0.68
4. Age - 0.55
5. Heart Rate - 0.42
6. BP Diastolic - 0.31 (lowest)

Right Card: **ROC Curve Area (AUC)**
- Large placeholder with gradient background
- Area chart icon in center
- Mean AUC Score: 0.94
- Subtitle: "Model discrimination ability"

---

## 🎯 Key User Flows

### Flow 1: New Patient Registration → First Prediction
```
Landing Page
    ↓
"Get Started" button
    ↓
Registration Form (name, age, gender, email)
    ↓
Submit
    ↓
Dashboard (displays "Welcome back, [Name]")
    ↓
"Start New Prediction" button
    ↓
Diagnostic Engine (4-step form)
    ↓
Step 1: Select Symptoms
Step 2: Set Severity & Duration
Step 3: Enter Vitals
Step 4: Review & Submit
    ↓
"Generate Prediction" button
    ↓
Results Page (top 3 diseases with confidence)
    ↓
"Book Specialist" or "Download PDF"
```

### Flow 2: Dashboard → New Prediction → Results
```
Dashboard
    ↓
"Start New Prediction"
    ↓
[4-step diagnostic form]
    ↓
Results (with AI Health Assistant)
    ↓
"Back to Dashboard" or "New Prediction"
```

### Flow 3: Analytics Deep Dive
```
Dashboard
    ↓
Bottom Nav: "Analytics"
    ↓
Health Analytics Page
    ↓
View trends, history, export data
    ↓
Back to Dashboard
```

### Flow 4: Research & Academic Presentation
```
Any Page
    ↓
Bottom Nav: "Analytics"
    ↓
(Alternative: Side menu on desktop)
    ↓
Research Dashboard
    ↓
View Model Performance, Feature Importance, AUC
    ↓
Export metrics for presentation
```

---

## 🎨 Design System Implementation

### Color Variables
```css
--primary: #003d9b (Medical Blue - Primary actions, highlights)
--primary-container: #0052cc (Slightly lighter, high emphasis buttons)
--secondary: #00687b (Teal - Secondary actions, AI elements)
--secondary-container: #50dcff (Light cyan - Badges, confidence highlights)
--tertiary: #432f9c (Purple - Alternative accent)
--error: #ba1a1a (Red - High risk, critical alerts)
--surface: #f8f9fb (Very light gray - Page background)
--on-surface: #191c1e (Dark gray - Primary text)
--outline: #737685 (Medium gray - Borders, secondary text)
```

### Typography Scale
```css
Display Large: 48px, 700 weight, -0.02em letter-spacing
Headline Large: 32px, 600 weight, -0.01em letter-spacing
Title Medium: 20px, 600 weight
Body Large: 16px, 400 weight
Body Medium: 14px, 400 weight
Label Small: 12px, 600 weight, 0.05em letter-spacing
```

### Spacing (4px baseline grid)
- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 48px

### Border Radius
- Default: 8px (buttons, inputs)
- lg: 12px (cards)
- full: 9999px (pills, chips)

### Shadows
- Card shadow: 0 4px 12px rgba(0,0,0,0.04)
- Button hover: 0 8px 16px rgba(0,82,204,0.3)

---

## 📱 Responsive Breakpoints

### Mobile (< 768px)
- Single-column layout
- Full-width cards with 16px margins
- Bottom navigation bar (fixed)
- Hamburger menu (optional implementation)
- Stack form fields vertically

### Tablet (768px - 1024px)
- 2-column layout where applicable
- Vitals grid: 2x2
- Wider cards with more breathing room
- Sidebar hidden or collapsed

### Desktop (> 1024px)
- Multi-column layouts
- Sidebar navigation (optional)
- 3+ column grids for vitals
- Wider content max-width (1440px)

---

## ⚙️ State Management Details

### AppState Structure
```javascript
appState = {
    currentPage: 'landing' | 'register' | 'dashboard' | 'diagnostics' | 'results' | 'analytics' | 'research',
    
    user: {
        name: string,
        age: number,
        gender: string,
        email: string,
        id: string (optional, from backend),
        emergencyContact: string (optional),
        bloodGroup: string (optional)
    },
    
    predictions: [
        {
            id: string,
            timestamp: date,
            symptoms: string[],
            results: { disease, probability, riskLevel }[],
            confidence: number
        }
    ],
    
    diagnosticForm: {
        step: 1-4,
        symptoms: string[],
        severity: { [symptom]: 'Mild' | 'Moderate' | 'Severe' },
        duration: { [symptom]: number },
        temperature: string,
        bloodPressure: string,
        heartRate: string,
        bloodSugar: string,
        oxygenSat: string
    }
}
```

### Form Reset Behavior
When navigating to `diagnostics`, the form resets to:
```javascript
{
    step: 1,
    symptoms: [],
    severity: {},
    duration: {},
    temperature: '',
    bloodPressure: '',
    heartRate: '',
    bloodSugar: '',
    oxygenSat: ''
}
```

---

## 🔧 Event Listeners

### Form Submission
```javascript
form.addEventListener('submit', (e) => {
    e.preventDefault();
    // Validate, store user data, navigate
});
```

### Symptom Toggles
```javascript
toggleSymptom(symptomName) // Add/remove from array
```

### Form Navigation
```javascript
nextStep() // Increment form.step
prevStep() // Decrement form.step
```

### Page Navigation
```javascript
navigate(pageName) // Update currentPage, re-render
```

### Vital Input Changes
```javascript
setVital(fieldName, value) // Store in diagnosticForm
```

---

## 🎬 Animations & Transitions

### Fade-In Animation
Applied to main form containers:
```css
.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
```

### Button Hover Effects
```css
.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 16px rgba(0, 82, 204, 0.3);
}
```

### Input Focus States
```css
.input-field:focus {
    border-color: var(--primary);
    box-shadow: 0 0 0 3px rgba(0, 61, 155, 0.1);
}
```

### Symptom Chip Hover
```css
.symptom-chip:hover {
    border-color: var(--primary);
    background: #f3f4f6;
}

.symptom-chip.selected {
    background: var(--primary);
    color: white;
}
```

---

## 🔐 Data Persistence (localStorage)

Current implementation stores:
- User profile data (`appState.user`)
- Last visited page
- Theme preference (optional)

For production:
- Store patient ID from backend
- Store JWT auth token
- Persist predictions from backend API
- Clear sensitive data on logout

---

## 📊 Accessibility Features

- Semantic HTML structure
- Proper heading hierarchy (h1 → h2 → h3)
- Button focus states with visible indicators
- Color contrast ratios meet WCAG AA standards
- Material Design icons with proper sizing (24px minimum)
- Form labels properly associated with inputs
- Skip navigation links (optional enhancement)

---

## 🚀 Future Enhancement Roadmap

### Phase 2
- [ ] Telemedicine consultation booking
- [ ] Voice input for symptoms
- [ ] PDF report generation & download
- [ ] Medical report OCR upload
- [ ] Dark mode toggle
- [ ] Multi-language support (Hindi)

### Phase 3
- [ ] Family health profiles
- [ ] Health timeline visualization
- [ ] Medication tracking
- [ ] Lab test result integration
- [ ] Insurance portal integration
- [ ] Wearable device sync (Apple Health, Google Fit)

### Phase 4
- [ ] AI chat health assistant
- [ ] Emergency SOS button
- [ ] Hospital bed availability checker
- [ ] Health insurance claim automation
- [ ] Provider network directory
- [ ] Appointment scheduling integration

---

**Last Updated:** October 2023
**Version:** 1.0
**Status:** Ready for Academic Presentation
