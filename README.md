# 📊 Customer Churn Prediction App

A machine learning-powered web application built with Streamlit that predicts customer churn based on various customer attributes. This tool helps businesses identify customers who are likely to leave, enabling proactive retention strategies.

## 🎯 Features

- **Interactive Web Interface**: User-friendly Streamlit interface for easy data input
- **Real-time Predictions**: Instant churn predictions based on customer data
- **Machine Learning Model**: Pre-trained model for accurate churn prediction
- **Multiple Input Parameters**: Considers various customer characteristics including demographics, tenure, and contract details

## 📋 Prerequisites

- Python 3.7 or higher
- pip package manager

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/customer-churn-prediction.git
   cd customer-churn-prediction
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure model files are present**
   
   Make sure you have the following files in your project directory:
   - `customer_churn_model.pkl` - The trained machine learning model
   - `encoders.pkl` - Label encoders for categorical variables

## 💻 Usage

1. **Run the application**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**
   
   The app will automatically open in your default browser (usually at `http://localhost:8501`)

3. **Enter customer details**
   - Gender (Male/Female)
   - Senior Citizen status (0 or 1)
   - Partner (Yes/No)
   - Dependents (Yes/No)
   - Tenure (months)
   - Monthly Charges
   - Contract type (Month-to-month, One year, Two year)

4. **Get prediction**
   
   Click the "Predict Churn" button to see whether the customer is likely to churn or stay

## 📁 Project Structure

```
customer-churn-prediction/
│
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── customer_churn_model.pkl        # Trained ML model (not included)
├── encoders.pkl                    # Label encoders (not included)
└── README.md                       # Project documentation
```

## 🔧 Dependencies

- **streamlit**: Web application framework
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **joblib**: Model serialization
- **scikit-learn**: Machine learning library

## 📊 Input Features

The model uses the following features to predict churn:

| Feature | Type | Description |
|---------|------|-------------|
| Gender | Categorical | Customer's gender (Male/Female) |
| Senior Citizen | Binary | Whether customer is a senior citizen (0/1) |
| Partner | Categorical | Whether customer has a partner (Yes/No) |
| Dependents | Categorical | Whether customer has dependents (Yes/No) |
| Tenure | Numerical | Number of months the customer has stayed |
| Monthly Charges | Numerical | Monthly charges amount |
| Contract | Categorical | Contract type (Month-to-month/One year/Two year) |

## 🎯 Model Output

The app predicts one of two outcomes:
- **Customer will Churn 😞**: Indicates the customer is likely to leave
- **Customer will Stay 😀**: Indicates the customer is likely to remain

## 🔮 Future Enhancements

- [ ] Add probability scores for predictions
- [ ] Include feature importance visualization
- [ ] Add batch prediction capability for CSV uploads
- [ ] Implement model retraining interface
- [ ] Add historical prediction tracking
- [ ] Include customer retention recommendations

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.



## 🙏 Acknowledgments

- Dataset source: Kaggle
- Inspiration: Customer retention analytics
- Built with Streamlit and scikit-learn

---

⭐ If you find this project helpful, please consider giving it a star!
