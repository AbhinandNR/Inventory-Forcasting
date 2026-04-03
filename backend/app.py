from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import holidays
import joblib
import os
import random

app = Flask(__name__)
CORS(app)

model_path = os.path.join(os.path.dirname(__file__), 'model.joblib')
if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    model = None
    print("Warning: Model not found. Please run train_model.py first.")

def extract_features_batch(data_list):
    # data_list expected: [{'date': 'YYYY-MM-DD', 'store': int, 'item': int}, ...]
    df = pd.DataFrame(data_list)
    parts = df['date'].str.split('-', n=3, expand=True)
    df['year'] = parts[0].astype('int')
    df['month'] = parts[1].astype('int')
    df['day'] = parts[2].astype('int')
    
    def which_day(year, month, day):
        return datetime(year, month, day).weekday()
    
    df['weekday'] = df.apply(lambda x: which_day(x['year'], x['month'], x['day']), axis=1)
    df['weekend'] = df['weekday'].apply(lambda x: 1 if x >= 5 else 0)
    
    india_holidays = holidays.country_holidays('IN')
    df['holidays'] = df['date'].apply(lambda d: 1 if india_holidays.get(d) else 0)
    
    df['m1'] = np.sin(df['month'] * (2 * np.pi / 12))
    df['m2'] = np.cos(df['month'] * (2 * np.pi / 12))
    
    df.drop(['date', 'year'], axis=1, inplace=True)
    
    expected_order = ['store', 'item', 'month', 'day', 'weekday', 'weekend', 'holidays', 'm1', 'm2']
    return df[expected_order]

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500
        
    data = request.json
    if not data or 'date' not in data or 'store' not in data or 'item' not in data:
        return jsonify({'error': 'Missing required fields: date, store, item'}), 400
        
    try:
        features_df = extract_features_batch([data])
        prediction = model.predict(features_df)[0]
        predicted_sales = max(0, int(round(prediction)))
        
        return jsonify({
            'date': data['date'],
            'store': data['store'],
            'item': data['item'],
            'predicted_sales': predicted_sales
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/dashboard/<int:store_id>', methods=['GET'])
def dashboard(store_id):
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        target_date = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')
        # We trained on items 1 to 5. We'll generate a dashboard for these.
        items = list(range(1, 6))
        
        # Build batch request
        # Mocking generic product names
        product_names = ["Wireless Mouse", "Mechanical Keyboard", "USB-C Hub", "HD Monitor", "Laptop Stand"]
        
        data_list = []
        for i in items:
            data_list.append({
                'date': target_date,
                'store': store_id,
                'item': i
            })
            
        features_df = extract_features_batch(data_list)
        predictions = model.predict(features_df)
        
        response_data = []
        np.random.seed(store_id + datetime.now().day) # reproducible random for the day
        
        for idx, item in enumerate(items):
            expected_sales = max(0, int(round(predictions[idx])))
            current_stock = int(np.random.normal(30, 15)) # Mocked current stock
            current_stock = max(0, current_stock)
            
            status = "Adequate"
            if current_stock < expected_sales:
                status = "Restock"
            elif current_stock > expected_sales * 2 + 10:
                status = "Overstocked"
                
            response_data.append({
                'id': item,
                'name': product_names[idx],
                'current_stock': current_stock,
                'expected_sales': expected_sales,
                'status': status
            })
            
        return jsonify({
            'store': store_id,
            'target_period': 'Next 7 Days',
            'products': response_data
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products', methods=['POST'])
def add_product():
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500
    
    data = request.json
    store_id = data.get('store', 1)
    name = data.get('name', 'New Product')
    current_stock = data.get('current_stock', 0)
    ref_url = data.get('reference_url', '')
    
    # Simulate a web-trend factor based on reference URL length or hash
    trend_factor = 1.0
    if ref_url:
        # Pseudo-random but deterministic boost based on URL string
        np.random.seed(len(ref_url) + sum(ord(c) for c in ref_url))
        trend_factor = np.random.uniform(1.1, 1.8) # +10% to +80% boost
    
    try:
        target_date = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')
        # We will map "New Product" to a random valid item feature vector
        features_df = extract_features_batch([{
            'date': target_date,
            'store': store_id,
            'item': random.randint(1, 5) 
        }])
        
        prediction = model.predict(features_df)[0]
        expected_sales = max(0, int(round(prediction * trend_factor)))
        
        status = "Adequate"
        if int(current_stock) < expected_sales:
            status = "Restock"
        elif int(current_stock) > expected_sales * 2 + 10:
            status = "Overstocked"
            
        return jsonify({
            'id': random.randint(100, 999), 
            'name': name,
            'current_stock': int(current_stock),
            'expected_sales': expected_sales,
            'status': status,
            'trend_factor': round(trend_factor, 2),
            'reference_url': ref_url
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000, debug=True)
