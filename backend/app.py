"""
Flask API for Crop Yield Prediction
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder

app = Flask(__name__)
CORS(app)

# Global variables for model
model = None
crop_data = None
crop_encoder = None
country_encoder = None
feature_columns = ['Year', 'avg_temp', 'average_rain_fall_mm_per_year', 'pesticides_tonnes', 'crop_encoded', 'country_encoded']

def load_model_and_data():
    """Load the trained model and dataset"""
    global model, crop_data, crop_encoder, country_encoder
    
    try:
        # Load the merged dataset
        data_path = Path(__file__).parent.parent / 'data' / 'yield_df.csv'
        crop_data = pd.read_csv(data_path)
        
        # Encode crops and countries as numeric values
        crop_encoder = LabelEncoder()
        country_encoder = LabelEncoder()
        
        crop_data['crop_encoded'] = crop_encoder.fit_transform(crop_data['Item'])
        crop_data['country_encoded'] = country_encoder.fit_transform(crop_data['Area'])
        
        # Create feature matrix
        X = crop_data[['Year', 'avg_temp', 'average_rain_fall_mm_per_year', 'pesticides_tonnes', 'crop_encoded', 'country_encoded']].copy()
        y = crop_data['hg/ha_yield']
        
        # Remove any remaining NaN values
        valid_idx = ~(X.isna().any(axis=1) | y.isna())
        X = X[valid_idx]
        y = y[valid_idx]
        
        # Train model
        model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1, max_depth=20)
        model.fit(X, y)
        
        print("✓ Model loaded and trained successfully with label encoding")
        return True
        
    except Exception as e:
        print(f"✗ Error loading model: {e}")
        return False

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'API is running'})

@app.route('/api/crops', methods=['GET'])
def get_crops():
    """Get list of available crops"""
    try:
        crops = crop_data['Item'].unique().tolist() if crop_data is not None else []
        return jsonify({
            'status': 'success',
            'crops': sorted(crops)
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/countries', methods=['GET'])
def get_countries():
    """Get list of available countries"""
    try:
        countries = crop_data['Area'].unique().tolist() if crop_data is not None else []
        return jsonify({
            'status': 'success',
            'countries': sorted(countries)
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/predict', methods=['POST'])
def predict():
    """Predict crop yield"""
    try:
        data = request.json
        
        crop_name = data.get('crop_name', '')
        month = int(data.get('month', 6))
        country = data.get('country', 'United States')
        
        # Validate inputs
        if not crop_name or month < 1 or month > 12:
            return jsonify({
                'status': 'error',
                'message': 'Invalid crop name or month'
            }), 400
        
        # Get crop-country specific data from historical records
        crop_country_data = crop_data[(crop_data['Item'] == crop_name) & (crop_data['Area'] == country)]
        
        if crop_country_data.empty:
            # Use country and crop averages if no specific data
            country_data = crop_data[crop_data['Area'] == country]
            if country_data.empty:
                return jsonify({
                    'status': 'error',
                    'message': f'No data available for country: {country}'
                }), 400
            
            avg_temp = country_data['avg_temp'].mean()
            avg_rain = country_data['average_rain_fall_mm_per_year'].mean()
            avg_pesticide = country_data['pesticides_tonnes'].mean()
        else:
            # Use actual crop-country averages
            avg_temp = crop_country_data['avg_temp'].mean()
            avg_rain = crop_country_data['average_rain_fall_mm_per_year'].mean()
            avg_pesticide = crop_country_data['pesticides_tonnes'].mean()
        
        # Use average year from data
        year = int(crop_data['Year'].mean())
        
        # Encode crop and country using the trained encoders
        try:
            crop_encoded = crop_encoder.transform([crop_name])[0]
        except ValueError:
            crop_encoded = crop_encoder.classes_[0]
        
        try:
            country_encoded = country_encoder.transform([country])[0]
        except ValueError:
            country_encoded = country_encoder.classes_[0]
        
        # Create feature vector with encoded values
        features = np.array([[year, avg_temp, avg_rain, avg_pesticide, crop_encoded, country_encoded]])
        
        # Make prediction
        prediction = model.predict(features)[0]
        
        # Ensure prediction is reasonable (within data range)
        prediction = max(50, min(prediction, 500000))
        
        # Determine yield quality
        if prediction > 200000:
            quality = "Excellent"
        elif prediction > 100000:
            quality = "Very Good"
        elif prediction > 50000:
            quality = "Good"
        else:
            quality = "Moderate"
        
        return jsonify({
            'status': 'success',
            'prediction': round(float(prediction), 2),
            'crop': crop_name,
            'month': month,
            'country': country,
            'unit': 'hg/ha',
            'quality': quality,
            'message': f'Predicted yield for {crop_name} in {country}: {round(float(prediction), 0):,.0f} hg/ha ({quality})'
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/predict-batch', methods=['POST'])
def predict_batch():
    """Predict yield for multiple crops"""
    try:
        data = request.json
        crops = data.get('crops', [])
        month = int(data.get('month', 6))
        country = data.get('country', 'United States')
        
        predictions = []
        
        for crop in crops:
            # Get average year from data
            year = int(crop_data['Year'].mean())
            
            # Get crop-country specific data
            crop_country_data = crop_data[(crop_data['Item'] == crop) & (crop_data['Area'] == country)]
            
            if crop_country_data.empty:
                # Use country averages if no specific data
                country_data = crop_data[crop_data['Area'] == country]
                if country_data.empty:
                    predictions.append({
                        'crop': crop,
                        'prediction': None,
                        'unit': 'hg/ha',
                        'error': f'No data for {crop} in {country}'
                    })
                    continue
                avg_temp = country_data['avg_temp'].mean()
                avg_rain = country_data['average_rain_fall_mm_per_year'].mean()
                avg_pesticide = country_data['pesticides_tonnes'].mean()
            else:
                avg_temp = crop_country_data['avg_temp'].mean()
                avg_rain = crop_country_data['average_rain_fall_mm_per_year'].mean()
                avg_pesticide = crop_country_data['pesticides_tonnes'].mean()
            
            # Encode crop and country
            try:
                crop_encoded = crop_encoder.transform([crop])[0]
            except ValueError:
                crop_encoded = crop_encoder.classes_[0]
            
            try:
                country_encoded = country_encoder.transform([country])[0]
            except ValueError:
                country_encoded = country_encoder.classes_[0]
            
            # Create feature vector
            features = np.array([[year, avg_temp, avg_rain, avg_pesticide, crop_encoded, country_encoded]])
            
            # Make prediction
            prediction = model.predict(features)[0]
            prediction = max(50, min(prediction, 500000))
            
            # Determine quality
            if prediction > 200000:
                quality = "Excellent"
            elif prediction > 100000:
                quality = "Very Good"
            elif prediction > 50000:
                quality = "Good"
            else:
                quality = "Moderate"
            
            predictions.append({
                'crop': crop,
                'prediction': round(float(prediction), 2),
                'unit': 'hg/ha',
                'quality': quality
            })
        
        return jsonify({
            'status': 'success',
            'predictions': predictions,
            'country': country,
            'month': month
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    import os
    debug_mode = os.getenv('FLASK_ENV') == 'development'
    if load_model_and_data():
        app.run(debug=debug_mode, port=5000, host='0.0.0.0')
    else:
        print("Failed to load model and data")
