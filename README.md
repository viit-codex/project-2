# Health SymptomSense - AI-Powered Disease Prediction System

Our innovative platform empowers users to understand and manage their health with ease. By harnessing the power of machine learning, we analyze user-input symptoms to predict potential diseases with high accuracy.

## 🚀 Quick Start

### Option 1: Easy Startup (Recommended)
1. **Double-click `start_app.bat`** (Windows) or run `start_app.ps1` (PowerShell)
2. The script will automatically:
   - Check if Python is installed
   - Verify all required files exist
   - Install missing dependencies
   - Start the Flask server
   - Open your browser to the correct URL

### Option 2: Manual Startup
1. Open Command Prompt or PowerShell in the project directory
2. Run: `python main.py`
3. Open your browser and go to: `http://localhost:5000`

## ⚠️ Important Notes

- **DO NOT** open `index.html` directly in your browser
- **ALWAYS** access the application via `http://localhost:5000`
- The HTML file uses Flask template syntax that only works through the Flask server

## 📋 Prerequisites

- Python 3.7 or higher
- Required Python packages:
  - Flask
  - pandas
  - numpy
  - scikit-learn
  - pickle

## 🛠️ Installation

If you don't have the required packages, install them:

```bash
pip install flask pandas numpy scikit-learn
```

## 📁 Project Structure

```
DSML Project/
├── main.py                 # Flask application
├── start_app.bat          # Windows batch startup script
├── start_app.ps1          # PowerShell startup script
├── models/
│   └── svc.pkl            # Trained ML model
├── datasets/              # CSV data files
│   ├── description.csv
│   ├── precautions_df.csv
│   ├── medications.csv
│   ├── diets.csv
│   ├── workout_df.csv
│   └── symtoms_df.csv
├── templates/
│   └── index.html         # Main web interface
└── static/                # Static assets
```

## 🎯 How to Use

1. **Start the application** using one of the methods above
2. **Open your browser** and go to `http://localhost:5000`
3. **Enter symptoms** in the text field (comma-separated)
   - Example: `fatigue, cough, high_fever, breathlessness`
4. **Click "Predict Disease"** to get results
5. **View detailed information** by clicking the result buttons:
   - Disease name
   - Description
   - Precautions
   - Medications
   - Workouts
   - Diets

## 🔧 Troubleshooting

### "File not found" Error
- **Problem**: You opened `index.html` directly in the browser or used an editor preview URL (for example `http://127.0.0.1:3002`) that does not run the Flask backend.
- **Solution**: Start the app with `python main.py` (or the startup scripts) and always access it via the URL shown in the terminal, typically `http://localhost:5000`.

### Model Loading Issues
- The application includes a fallback model if the main model fails to load
- Check the console output for detailed error messages

### Port Already in Use
- If port 5000 is busy, modify `main.py` line 232 to use a different port
- Example: `app.run(debug=True, host='0.0.0.0', port=5001)`

### Missing Dependencies
- Run: `pip install flask pandas numpy scikit-learn`
- Or use the startup scripts which will install them automatically

## 🏥 Features

- **Seamless User Experience** – Intuitive interface for entering symptoms
- **AI-Powered Disease Prediction** – Advanced machine learning models
- **Personalized Health Insights** – Tailored recommendations including:
  - Top 5 medicines
  - Prescription details
  - Custom workout routines
  - Dietary recommendations
- **Voice Input Support** – Speak your symptoms naturally
- **Responsive Design** – Works on desktop and mobile devices

## 🔒 Privacy & Security

- Your health data is handled with the highest security standards
- No data is stored permanently on our servers
- All processing happens locally on your machine

## 🤖 Technical Details

- **Backend**: Flask (Python)
- **ML Model**: Support Vector Classifier (SVC)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Tailwind CSS
- **Icons**: Lucide Icons

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Verify all files are in the correct locations
3. Ensure Python and required packages are installed
4. Check the console output for error messages

## 🎉 Take Control of Your Health Today!

Your well-being is our top priority. Get the insights and tools you need to live a healthier, happier life with our Personalized Medical Recommendation System!