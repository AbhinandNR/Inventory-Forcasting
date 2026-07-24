# Inventory Forecasting System

A modern, full-stack inventory management and demand forecasting application built with React and Flask. This system helps businesses optimize their inventory levels through AI-powered demand predictions and intelligent stock management.

## 🚀 Features

### Core Functionality
- **Demand Forecasting**: ML-powered predictions using historical sales data
- **Real-time Dashboard**: Interactive dashboard with inventory insights
- **Product Management**: Add, update, and track inventory items
- **Multi-store Support**: Manage inventory across multiple store locations
- **Smart Alerts**: Low stock warnings and reorder recommendations

### Technical Features
- **Dark/Light Theme**: Toggle between light and dark modes
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Real-time Updates**: Live data synchronization
- **RESTful API**: Clean and efficient backend architecture

## 🏗️ Architecture

### Frontend (React)
- **React 19.2.3**: Modern React with hooks and context API
- **Firebase Integration**: For authentication and data storage
- **CSS3**: Custom styling with responsive design
- **Theme Context**: Centralized theme management

### Backend (Flask)
- **Flask**: Lightweight Python web framework
- **Machine Learning**: Scikit-learn model for demand forecasting
- **Pandas**: Data manipulation and analysis
- **CORS**: Cross-origin resource sharing enabled

### ML Model
- **Feature Engineering**: Date-based features, holidays, seasonal patterns
- **Regression Model**: Trained on historical sales data
- **Batch Processing**: Efficient prediction for multiple items

## 📁 Project Structure

```
inventoryforcasting/
├── inventoryforcasting/          # React Frontend
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── Dashboard.js         # Main dashboard component
│   │   ├── DemandForecast.js    # Forecasting component
│   │   ├── ThemeContext.js      # Theme management
│   │   ├── Config.js           # App configuration
│   │   └── App.js              # Main app component
│   ├── package.json
│   └── README.md
├── backend/                     # Flask Backend
│   ├── app.py                  # Main Flask application
│   ├── model.joblib            # Trained ML model
│   ├── train_model.py          # Model training script
│   └── requirements.txt        # Python dependencies
└── README.md                   # This file
```

## 🛠️ Installation & Setup

### Prerequisites
- Node.js (v16 or higher)
- Python (v3.8 or higher)
- pip (Python package manager)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Train the ML model (optional if model.joblib exists):
```bash
python train_model.py
```

4. Start the Flask server:
```bash
python app.py
```

The backend will be running on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd inventoryforcasting
```

2. Install Node.js dependencies:
```bash
npm install
```

3. Start the React development server:
```bash
npm start
```

The frontend will be running on `http://localhost:3000`

## 📊 API Endpoints

### Dashboard
- `GET /api/dashboard/{store_id}` - Get dashboard data for a specific store

### Products
- `POST /api/products` - Add a new product
- `GET /api/products/{store_id}` - Get all products for a store
- `PUT /api/products/{product_id}` - Update product details

### Predictions
- `POST /predict` - Get demand predictions for products

## 🤖 Machine Learning Model

### Features Used
- **Temporal Features**: Month, day, weekday
- **Seasonal Patterns**: Sinusoidal month encoding
- **Holiday Effects**: Indian holidays calendar
- **Weekend Indicators**: Weekend vs weekday patterns

### Model Training
The model is trained on historical sales data with the following steps:
1. Data preprocessing and feature engineering
2. Model training using regression algorithms
3. Model serialization with joblib
4. Validation and performance evaluation

## 🎨 UI Components

### Dashboard
- **Product Cards**: Visual representation of inventory items
- **Sales Metrics**: Expected sales and performance indicators
- **Stock Levels**: Current inventory status
- **Add Product Form**: Quick product addition interface

### Demand Forecast
- **Prediction Charts**: Visual demand forecasts
- **Time Series Analysis**: Historical and predicted trends
- **Confidence Intervals**: Prediction uncertainty visualization

## 🔧 Configuration

### Firebase Configuration
Update `src/Config.js` with your Firebase credentials:
```javascript
export const firebaseConfig = {
  apiKey: "your-api-key",
  authDomain: "your-auth-domain",
  projectId: "your-project-id",
  // ... other config
};
```

### Backend Configuration
- Flask app runs on port 5000 by default
- Model path: `backend/model.joblib`
- CORS enabled for frontend communication

## 🚀 Deployment

### Frontend Deployment
```bash
npm run build
```
Deploy the `build` folder to your hosting service.

### Backend Deployment
- Use a WSGI server like Gunicorn for production
- Set up environment variables for sensitive data
- Configure proper CORS settings for your domain

## 🧪 Testing

### Frontend Tests
```bash
npm test
```

### Backend Tests
```bash
python -m pytest
```

## 📈 Performance

### Optimization Features
- **Lazy Loading**: Components load on demand
- **Caching**: API responses cached for better performance
- **Batch Processing**: ML predictions processed in batches
- **Responsive Design**: Optimized for various screen sizes

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

1. **Model not found error**
   - Run `python train_model.py` in the backend directory
   - Ensure `model.joblib` exists in the backend folder

2. **CORS errors**
   - Ensure Flask backend is running on port 5000
   - Check CORS configuration in `app.py`

3. **Firebase connection issues**
   - Verify Firebase configuration in `src/Config.js`
   - Check Firebase rules for proper access

4. **Build failures**
   - Clear node_modules and reinstall: `rm -rf node_modules && npm install`
   - Check for any dependency conflicts

## 📞 Support

For support and questions:
- Create an issue in the GitHub repository
- Check the troubleshooting section above
- Review the API documentation

---

**Built with ❤️ using React, Flask, and Machine Learning**
