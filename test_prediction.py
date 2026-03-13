#!/usr/bin/env python3
"""
Simple test script to verify the prediction functionality works correctly
"""

import requests
import json

def test_prediction():
    """Test the prediction endpoint"""
    url = "http://localhost:5000/predict"
    
    # Test data
    test_symptoms = "fatigue, cough, high_fever, breathlessness"
    
    data = {
        'symptoms': test_symptoms
    }
    
    try:
        print("Testing prediction endpoint...")
        print(f"Symptoms: {test_symptoms}")
        
        response = requests.post(url, data=data)
        
        if response.status_code == 200:
            print("✅ Request successful!")
            print(f"Response length: {len(response.text)} characters")
            
            # Check if results section is in the response
            if "Results" in response.text:
                print("✅ Results section found in response!")
            else:
                print("❌ Results section NOT found in response")
                
            # Check if predicted_disease is in the response
            if "predicted_disease" in response.text or "Debug Info" in response.text:
                print("✅ Prediction data found in response!")
            else:
                print("❌ Prediction data NOT found in response")
                
        else:
            print(f"❌ Request failed with status code: {response.status_code}")
            print(f"Response: {response.text[:200]}...")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to Flask server. Make sure it's running on http://localhost:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_prediction()
