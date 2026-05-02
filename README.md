   Placement Prediction App

  Live App: 
https://placement-prediction-app-ndykdhrzvnlxw7ovv3ax9m.streamlit.app/

---

   Overview
This project is a Machine Learning based web application that predicts whether a student is likely to be placed based on academic performance, skills, and other factors.

The model is built using **XGBoost** and deployed using **Streamlit Cloud** for real-time interaction.

---

   Features
-   Predict placement status (Placed / Not Placed)
-   Real-time prediction using user inputs
-   Shows probability of placement
-   Fast and interactive UI
-   Deployed as a live web application

---

 Tech Stack
- **Python**
- **Pandas, NumPy**
- **Scikit-learn**
- **XGBoost**
- **Streamlit**
- **GitHub**
- **Streamlit Cloud (Deployment)**

---

  Project Structure
placement-prediction-app/
│
├── app.py # Streamlit app
├── campus.csv # Dataset
├── requirements.txt # Dependencies
└── README.md # Project documentation


---

  How It Works
1. Dataset is loaded and preprocessed
2. Categorical features are encoded using One-Hot Encoding
3. Data is split into input (X) and target (y)
4. Model is trained using XGBoost
5. User inputs are taken via Streamlit UI
6. Model predicts placement status

---

  How to Run Locally

# Clone the repo
git clone https://github.com/Om23131212/placement-prediction-app.git

# Go to project folder
cd placement-prediction-app

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
