# 🏠 Boston House Price Prediction App

A machine learning web application built with Streamlit that predicts house prices in Boston based on various housing and neighborhood characteristics. This tool uses the classic Boston Housing dataset to provide real-time price predictions.

## 🎯 Features

- **Interactive Web Interface**: Clean, user-friendly Streamlit interface with organized input fields
- **Real-time Predictions**: Instant house price predictions based on 12 key features
- **Comprehensive Inputs**: Considers crime rates, accessibility, demographics, and property characteristics
- **Visual Feedback**: Clear display of predictions with input summary
- **Helpful Tooltips**: Each feature includes helpful descriptions

## 📋 Prerequisites

- Python 3.7 or higher
- pip package manager

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/boston-house-price-prediction.git
   cd boston-house-price-prediction
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure model files are present**
   
   Make sure you have the following files in your project directory:
   - `customer_churn_model.pkl` - The trained machine learning model
   - `encoders.pkl` - Encoders for features (if applicable)

## 💻 Usage

1. **Run the application**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**
   
   The app will automatically open at `http://localhost:8501`

3. **Enter house details**
   
   Fill in the 12 features in the two-column layout

4. **Get prediction**
   
   Click "🔮 Predict House Price" to see the estimated price

## 📁 Project Structure

```
boston-house-price-prediction/
│
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── customer_churn_model.pkl        # Trained ML model
├── encoders.pkl                    # Feature encoders
└── README.md                       # Project documentation
```

## 🔧 Dependencies

- **streamlit**: Web application framework
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **joblib**: Model serialization
- **scikit-learn**: Machine learning library

## 📊 Input Features

The model uses 12 features from the Boston Housing dataset:

| Feature | Description | Range |
|---------|-------------|-------|
| **CRIM** | Per capita crime rate by town | 0-100 |
| **ZN** | Proportion of residential land zoned for lots over 25,000 sq.ft. | 0-100% |
| **INDUS** | Proportion of non-retail business acres per town | 0-30% |
| **CHAS** | Charles River dummy variable (1 if bounds river; 0 otherwise) | 0 or 1 |
| **NOX** | Nitric oxides concentration (parts per 10 million) | 0-1 |
| **RM** | Average number of rooms per dwelling | 3-10 |
| **AGE** | Proportion of owner-occupied units built prior to 1940 | 0-100% |
| **DIS** | Weighted distances to five Boston employment centres | 1-15 |
| **RAD** | Index of accessibility to radial highways | 1-24 |
| **TAX** | Full-value property-tax rate per $10,000 | 100-800 |
| **PTRATIO** | Pupil-teacher ratio by town | 10-25 |
| **LSTAT** | % lower status of the population | 0-40% |

## 🎯 Model Output

The app predicts the median value of owner-occupied homes in $1000s. For example, a prediction of 25.5 means $25,500.

## 🔮 Future Enhancements

- [ ] Add confidence intervals for predictions
- [ ] Include feature importance visualization
- [ ] Add batch prediction capability for CSV uploads
- [ ] Implement comparison with actual market prices
- [ ] Add interactive maps for location-based features
- [ ] Include model performance metrics display
- [ ] Add historical price trend analysis

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Dataset Note

The Boston Housing dataset has been deprecated in scikit-learn due to ethical concerns. This project is for educational purposes. Consider using alternative housing datasets for production applications.


---

⭐ If you find this project helpful, please consider giving it a star!