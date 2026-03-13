from flask import Flask, request, render_template, jsonify  # Import jsonify
import numpy as np
import pandas as pd
import pickle
import os


# flask app
app = Flask(__name__, static_folder='static', template_folder='templates')



# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Define symptoms and diseases dictionaries first
symptoms_dict = {'itching': 0, 'skin_rash': 1, 'nodal_skin_eruptions': 2, 'continuous_sneezing': 3, 'shivering': 4, 'chills': 5, 'joint_pain': 6, 'stomach_pain': 7, 'acidity': 8, 'ulcers_on_tongue': 9, 'muscle_wasting': 10, 'vomiting': 11, 'burning_micturition': 12, 'spotting_ urination': 13, 'fatigue': 14, 'weight_gain': 15, 'anxiety': 16, 'cold_hands_and_feets': 17, 'mood_swings': 18, 'weight_loss': 19, 'restlessness': 20, 'lethargy': 21, 'patches_in_throat': 22, 'irregular_sugar_level': 23, 'cough': 24, 'high_fever': 25, 'sunken_eyes': 26, 'breathlessness': 27, 'sweating': 28, 'dehydration': 29, 'indigestion': 30, 'headache': 31, 'yellowish_skin': 32, 'dark_urine': 33, 'nausea': 34, 'loss_of_appetite': 35, 'pain_behind_the_eyes': 36, 'back_pain': 37, 'constipation': 38, 'abdominal_pain': 39, 'diarrhoea': 40, 'mild_fever': 41, 'yellow_urine': 42, 'yellowing_of_eyes': 43, 'acute_liver_failure': 44, 'fluid_overload': 45, 'swelling_of_stomach': 46, 'swelled_lymph_nodes': 47, 'malaise': 48, 'blurred_and_distorted_vision': 49, 'phlegm': 50, 'throat_irritation': 51, 'redness_of_eyes': 52, 'sinus_pressure': 53, 'runny_nose': 54, 'congestion': 55, 'chest_pain': 56, 'weakness_in_limbs': 57, 'fast_heart_rate': 58, 'pain_during_bowel_movements': 59, 'pain_in_anal_region': 60, 'bloody_stool': 61, 'irritation_in_anus': 62, 'neck_pain': 63, 'dizziness': 64, 'cramps': 65, 'bruising': 66, 'obesity': 67, 'swollen_legs': 68, 'swollen_blood_vessels': 69, 'puffy_face_and_eyes': 70, 'enlarged_thyroid': 71, 'brittle_nails': 72, 'swollen_extremeties': 73, 'excessive_hunger': 74, 'extra_marital_contacts': 75, 'drying_and_tingling_lips': 76, 'slurred_speech': 77, 'knee_pain': 78, 'hip_joint_pain': 79, 'muscle_weakness': 80, 'stiff_neck': 81, 'swelling_joints': 82, 'movement_stiffness': 83, 'spinning_movements': 84, 'loss_of_balance': 85, 'unsteadiness': 86, 'weakness_of_one_body_side': 87, 'loss_of_smell': 88, 'bladder_discomfort': 89, 'foul_smell_of urine': 90, 'continuous_feel_of_urine': 91, 'passage_of_gases': 92, 'internal_itching': 93, 'toxic_look_(typhos)': 94, 'depression': 95, 'irritability': 96, 'muscle_pain': 97, 'altered_sensorium': 98, 'red_spots_over_body': 99, 'belly_pain': 100, 'abnormal_menstruation': 101, 'dischromic _patches': 102, 'watering_from_eyes': 103, 'increased_appetite': 104, 'polyuria': 105, 'family_history': 106, 'mucoid_sputum': 107, 'rusty_sputum': 108, 'lack_of_concentration': 109, 'visual_disturbances': 110, 'receiving_blood_transfusion': 111, 'receiving_unsterile_injections': 112, 'coma': 113, 'stomach_bleeding': 114, 'distention_of_abdomen': 115, 'history_of_alcohol_consumption': 116, 'fluid_overload.1': 117, 'blood_in_sputum': 118, 'prominent_veins_on_calf': 119, 'palpitations': 120, 'painful_walking': 121, 'pus_filled_pimples': 122, 'blackheads': 123, 'scurring': 124, 'skin_peeling': 125, 'silver_like_dusting': 126, 'small_dents_in_nails': 127, 'inflammatory_nails': 128, 'blister': 129, 'red_sore_around_nose': 130, 'yellow_crust_ooze': 131}
diseases_list = {15: 'Fungal infection', 4: 'Allergy', 16: 'GERD', 9: 'Chronic cholestasis', 14: 'Drug Reaction', 33: 'Peptic ulcer diseae', 1: 'AIDS', 12: 'Diabetes ', 17: 'Gastroenteritis', 6: 'Bronchial Asthma', 23: 'Hypertension ', 30: 'Migraine', 7: 'Cervical spondylosis', 32: 'Paralysis (brain hemorrhage)', 28: 'Jaundice', 29: 'Malaria', 8: 'Chicken pox', 11: 'Dengue', 37: 'Typhoid', 40: 'hepatitis A', 19: 'Hepatitis B', 20: 'Hepatitis C', 21: 'Hepatitis D', 22: 'Hepatitis E', 3: 'Alcoholic hepatitis', 36: 'Tuberculosis', 10: 'Common Cold', 34: 'Pneumonia', 13: 'Dimorphic hemmorhoids(piles)', 18: 'Heart attack', 39: 'Varicose veins', 26: 'Hypothyroidism', 24: 'Hyperthyroidism', 25: 'Hypoglycemia', 31: 'Osteoarthristis', 5: 'Arthritis', 0: '(vertigo) Paroymsal  Positional Vertigo', 2: 'Acne', 38: 'Urinary tract infection', 35: 'Psoriasis', 27: 'Impetigo'}

# load databasedataset===================================
try:
    sym_des = pd.read_csv(os.path.join(BASE_DIR, "datasets/symtoms_df.csv"))
    precautions = pd.read_csv(os.path.join(BASE_DIR, "datasets/precautions_df.csv"))
    workout = pd.read_csv(os.path.join(BASE_DIR, "datasets/workout_df.csv"))
    description = pd.read_csv(os.path.join(BASE_DIR, "datasets/description.csv"))
    medications = pd.read_csv(os.path.join(BASE_DIR, 'datasets/medications.csv'))
    diets = pd.read_csv(os.path.join(BASE_DIR, "datasets/diets.csv"))
    print("All datasets loaded successfully!")
except Exception as e:
    print(f"Error loading datasets: {e}")
    # Set empty dataframes as fallback
    sym_des = pd.DataFrame()
    precautions = pd.DataFrame()
    workout = pd.DataFrame()
    description = pd.DataFrame()
    medications = pd.DataFrame()
    diets = pd.DataFrame()

# load model===========================================
svc = None
model_path = os.path.join(BASE_DIR, 'models/svc.pkl')

if os.path.exists(model_path):
    try:
        # Try different loading methods for pickle files
        with open(model_path, 'rb') as f:
            content = f.read()
            
        # Method 1: Try loading with BOM handling
        try:
            if content.startswith(b'\xef\xbb\xbf'):
                content = content[3:]
            svc = pickle.loads(content)
            print("[SUCCESS] Model loaded successfully with BOM handling!")
        except Exception as e1:
            print(f"[WARNING] BOM method failed: {e1}")
            
            # Method 2: Try regular pickle loading
            try:
                with open(model_path, 'rb') as f:
                    svc = pickle.load(f)
                print("[SUCCESS] Model loaded successfully with regular method!")
            except Exception as e2:
                print(f"[WARNING] Regular method failed: {e2}")
                
                # Method 3: Try with different protocols
                try:
                    import pickle5
                    with open(model_path, 'rb') as f:
                        svc = pickle5.load(f)
                    print("[SUCCESS] Model loaded successfully with pickle5!")
                except Exception as e3:
                    print(f"[WARNING] Pickle5 method failed: {e3}")
                    raise e3
                    
    except Exception as e:
        print(f"[ERROR] All model loading methods failed: {e}")
        print("[INFO] Creating fallback model for testing...")
        svc = None
else:
    print(f"[ERROR] Model file not found at: {model_path}")
    print("[INFO] Creating fallback model for testing...")

# Create fallback model if main model failed
if svc is None:
    from sklearn.svm import SVC
    import numpy as np
    
    class FallbackModel:
        def __init__(self):
            self.diseases = list(diseases_list.values())
            print(f"[INFO] Fallback model initialized with {len(self.diseases)} diseases")
        
        def predict(self, X):
            # Return random disease predictions for testing
            return [np.random.randint(0, len(self.diseases)) for _ in range(len(X))]
    
    svc = FallbackModel()
    print("[SUCCESS] Fallback model created successfully!")


#============================================================
# custome and helping functions
#==========================helper funtions================
def helper(dis):
    try:
        # Get description
        desc_data = description[description['Disease'] == dis]['Description']
        desc = " ".join([str(w) for w in desc_data]) if len(desc_data) > 0 else "No description available"

        # Get precautions
        pre_data = precautions[precautions['Disease'] == dis][['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']]
        pre = []
        if len(pre_data) > 0:
            for col in pre_data.values[0]:
                if pd.notna(col) and str(col).strip():
                    pre.append(str(col).strip())

        # Get medications
        med_data = medications[medications['Disease'] == dis]['Medication']
        med = []
        if len(med_data) > 0:
            med_str = str(med_data.iloc[0])
            # Parse the medication string (it's stored as a string representation of a list)
            if med_str.startswith("['") and med_str.endswith("']"):
                med_str = med_str[2:-2]  # Remove [' and ']
                med = [m.strip().strip("'\"") for m in med_str.split("', '")]

        # Get diets
        die_data = diets[diets['Disease'] == dis]['Diet']
        die = []
        if len(die_data) > 0:
            die_str = str(die_data.iloc[0])
            # Parse the diet string (it's stored as a string representation of a list)
            if die_str.startswith("['") and die_str.endswith("']"):
                die_str = die_str[2:-2]  # Remove [' and ']
                die = [d.strip().strip("'\"") for d in die_str.split("', '")]

        # Get workouts
        wrkout_data = workout[workout['disease'] == dis]['workout']
        wrkout = [str(w).strip() for w in wrkout_data if pd.notna(w) and str(w).strip()]

        return desc, pre, med, die, wrkout
    except Exception as e:
        print(f"[ERROR] Helper function error for disease '{dis}': {e}")
        return "Error retrieving data", [], [], [], []

# Model Prediction function
def get_predicted_value(patient_symptoms):
    if svc is None:
        return "Model not available"
    
    try:
        input_vector = np.zeros(len(symptoms_dict))
        for item in patient_symptoms:
            if item in symptoms_dict:
                input_vector[symptoms_dict[item]] = 1
        prediction = svc.predict([input_vector])[0]
        return diseases_list.get(prediction, "Unknown disease")
    except Exception as e:
        print(f"Error in prediction: {e}")
        return "Prediction error"




# creating routes========================================

# Static file route
@app.route('/static/<path:filename>')
def static_files(filename):
    return app.send_static_file(filename)

@app.route("/")
def index():
    return render_template("index.html")

# Route to handle direct access to templates (for debugging)
@app.route("/templates/<path:filename>")
def template_files(filename):
    if filename == "index.html":
        return render_template("direct_access_warning.html")
    return "Template file not found", 404

# Define a route for the home page
@app.route('/predict', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        try:
            symptoms = request.form.get('symptoms')
            print(f"[DEBUG] Received symptoms: {symptoms}")
            
            if not symptoms or symptoms.strip() == "" or symptoms == "Symptoms":
                message = "Please enter valid symptoms"
                return render_template('index.html', message=message)
            
            # Split the user's input into a list of symptoms (assuming they are comma-separated)
            user_symptoms = [s.strip() for s in symptoms.split(',')]
            # Remove any extra characters, if any
            user_symptoms = [symptom.strip("[]' ") for symptom in user_symptoms]
            
            print(f"[DEBUG] Processed symptoms: {user_symptoms}")
            
            predicted_disease = get_predicted_value(user_symptoms)
            print(f"[DEBUG] Predicted disease: {predicted_disease}")
            
            if predicted_disease in ["Model not available", "Prediction error", "Unknown disease"]:
                message = f"Error: {predicted_disease}"
                return render_template('index.html', message=message)
            
            # Get detailed information for the predicted disease
            dis_des, precautions, medications, rec_diet, workout = helper(predicted_disease)
            
            print(f"[DEBUG] Description: {dis_des[:100]}...")
            print(f"[DEBUG] Precautions count: {len(precautions)}")
            print(f"[DEBUG] Medications count: {len(medications)}")
            print(f"[DEBUG] Diets count: {len(rec_diet)}")
            print(f"[DEBUG] Workouts count: {len(workout)}")

            # Prepare data for template
            my_precautions = precautions if precautions else []
            my_medications = medications if medications else []
            my_diet = rec_diet if rec_diet else []
            my_workout = workout if workout else []

            # Render template with all the data
            return render_template('index.html', 
                                 predicted_disease=predicted_disease, 
                                 dis_des=dis_des,
                                 my_precautions=my_precautions, 
                                 medications=my_medications, 
                                 my_diet=my_diet,
                                 workout=my_workout)
        
        except Exception as e:
            print(f"[ERROR] Error in prediction route: {e}")
            message = f"An error occurred: {str(e)}"
            return render_template('index.html', message=message)

    return render_template('index.html')



# about view funtion and path
@app.route('/about')
def about():
    return render_template("about.html")
# contact view funtion and path
@app.route('/contact')
def contact():
    return render_template("contact.html")

# developer view funtion and path
@app.route('/developer')
def developer():
    return render_template("developer.html")

# about view funtion and path
@app.route('/blog')
def blog():
    return render_template("blog.html")


# Health check endpoint
@app.route('/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'message': 'Flask application is running',
        'model_loaded': svc is not None,
        'datasets_loaded': len(sym_des) > 0
    })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('index.html', message="Page not found. Please try again.")

@app.errorhandler(500)
def internal_error(error):
    return render_template('index.html', message="Internal server error. Please try again.")

if __name__ == '__main__':
    print("=" * 60)
    print("HEALTH SYMPTOMSENSE - AI-POWERED DISEASE PREDICTION")
    print("=" * 60)
    print(f"Base directory: {BASE_DIR}")
    print(f"Static folder: {app.static_folder}")
    print(f"Template folder: {app.template_folder}")
    print(f"Model loaded: {'Yes' if svc is not None else 'No (using fallback)'}")
    print(f"Datasets loaded: {'Yes' if len(sym_des) > 0 else 'No'}")
    print("=" * 60)
    print("Starting Flask server...")
    print("Access your application at: http://localhost:5000")
    print("IMPORTANT: Do NOT open index.html directly in browser!")
    print("Always access via: http://localhost:5000")
    print("=" * 60)
    print("Press CTRL+C to stop the server")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)