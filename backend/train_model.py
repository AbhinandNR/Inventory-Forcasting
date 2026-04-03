import pandas as pd
import numpy as np
from datetime import datetime, date, timedelta
import holidays
from xgboost import XGBRegressor
import joblib
import os

def generate_dummy_data():
    np.random.seed(42)
    start_date = date(2018, 1, 1)
    end_date = date(2022, 12, 31)
    date_range = [start_date + timedelta(days=x) for x in range((end_date - start_date).days + 1)]
    
    data = []
    # Create a small dataset for stores 1-3, items 1-5
    for store in range(1, 4):
        for item in range(1, 6):
            for d in date_range:
                # Add some seasonality and random noise
                day_of_year = d.timetuple().tm_yday
                base_sales = 20 + 10 * np.sin(2 * np.pi * day_of_year / 365.0)
                sales = int(base_sales + np.random.normal(0, 5))
                sales = max(0, sales) # Sales can't be negative
                data.append({
                    'date': d.strftime('%Y-%m-%d'),
                    'store': store,
                    'item': item,
                    'sales': sales
                })
    return pd.DataFrame(data)

def feature_engineering(df):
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
    
    df.drop('date', axis=1, inplace=True)
    return df

if __name__ == "__main__":
    print("Generating training data...")
    df = generate_dummy_data()
    print("Applying feature engineering...")
    df = feature_engineering(df)
    
    # Optional: remove outliers as per article
    df = df[df['sales'] < 140]
    
    features = df.drop(['sales', 'year'], axis=1)
    target = df['sales'].values
    
    print("Training XGBRegressor model...")
    model = XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
    model.fit(features, target)
    
    print("Saving model and features info...")
    joblib.dump(model, 'model.joblib')
    print("Model trained and saved to model.joblib successfully.")
