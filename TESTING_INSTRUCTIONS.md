# Testing Instructions for Health SymptomSense

## How to Test the Application

### 1. Start the Application
```bash
python main.py
```

### 2. Open Your Browser
Go to: `http://localhost:5000`

### 3. Test the Prediction
1. Enter symptoms in the text field, for example:
   - `fatigue, cough, high_fever, breathlessness`
   - `headache, nausea, vomiting`
   - `joint_pain, muscle_weakness, fatigue`

2. Click "Predict Disease"

3. You should see:
   - A "Results" section appears below the form
   - Debug information showing the predicted disease and data counts
   - Six buttons: Disease, Description, Precaution, Medications, Workouts, Diets

4. Click each button to see the detailed information in modals

### 4. What to Look For

✅ **Success Indicators:**
- Results section appears after prediction
- Debug info shows the predicted disease name
- Debug info shows counts for each data type (precautions, medications, etc.)
- Clicking buttons opens modals with information
- No errors in the terminal

❌ **Problem Indicators:**
- No results section appears
- Debug info shows empty or zero counts
- Error messages in terminal
- Modals are empty when opened

### 5. Troubleshooting

If you see issues:

1. **Check the terminal output** for any error messages
2. **Look at the debug information** in the yellow box on the website
3. **Try different symptoms** to see if the issue is symptom-specific
4. **Check if the model loaded properly** (look for "[SUCCESS] Model loaded" in terminal)

### 6. Expected Behavior

- The application should predict a disease based on symptoms
- Results should appear on the website, not just in the terminal
- Each result button should show relevant information when clicked
- The fallback model should work even if the main model fails to load

### 7. Test Cases

Try these symptom combinations:

1. **Common Cold**: `cough, runny_nose, mild_fever, headache`
2. **Flu**: `high_fever, fatigue, body_aches, cough`
3. **Allergy**: `itching, skin_rash, sneezing, watery_eyes`
4. **Digestive Issues**: `stomach_pain, nausea, vomiting, diarrhea`

Each should return different diseases with appropriate recommendations.
