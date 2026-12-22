# 🏥 Patient Waiting Time Prediction

<p align="center">
  <b>A Machine Learning Based Hospital Waiting Time Prediction System</b>
  <br>
  Predicting patient waiting times to support better hospital flow management.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 📌 Project Overview

Patient Waiting Time Prediction is a **Machine Learning project** designed to predict the estimated waiting time of patients in a hospital.

The application helps hospitals estimate patient waiting times based on relevant input details, supporting better patient flow management, resource planning, and an improved healthcare experience.

## 🎯 Project Objectives

- Predict the estimated waiting time of patients.
- Apply Machine Learning techniques to healthcare data.
- Provide an easy-to-use interface for entering patient and hospital information.
- Support better hospital resource and patient flow management.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Web Application | Streamlit |
| Model Serialization | Pickle |

## 🤖 Machine Learning Models

Three Machine Learning algorithms were implemented and evaluated to predict patient waiting time:

1. **Linear Regression**
2. **Decision Tree Regressor**
3. **Random Forest Regressor**

The models were compared based on their prediction performance. **Linear Regression achieved the best performance** among the three algorithms and was selected as the final prediction model.

### 📊 Model Comparison

| Algorithm | Result |
|---|---|
| Linear Regression | 🏆 Best Performing Model |
| Decision Tree Regressor | Evaluated |
| Random Forest Regressor | Evaluated |

The selected trained model and feature-column information are saved as `.sav` files and loaded into the Streamlit application to generate predictions.

## ✨ Key Features

- 🏥 User-friendly Streamlit interface.
- 📋 Patient and hospital information input.
- 🤖 Machine Learning-based waiting time prediction.
- ⏱️ Displays the predicted patient waiting time.
- 💻 Simple and interactive application.

## 📂 Project Structure

```text
Patient Waiting Time Prediction/
│
├── Prediction/
│   ├── .streamlit/
│   │   └── config.toml
│   ├── waiting_time_prediction.py
│   ├── Hospital Wait Time Data.csv
│   ├── feature_columns.sav
│   ├── waiting_tym_pred.sav
│   └── case-healthplus-mobile-nurses.webp
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project directory**

```bash
cd "Patient Waiting Time Prediction"
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

For Windows:

```bash
.venv\Scripts\activate
```

**5. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit application**

```bash
streamlit run Prediction/waiting_time_prediction.py
```

## 📊 Dataset

The project uses hospital waiting time data for training and developing the prediction model.

## 🚀 Future Improvements

- Improve prediction accuracy through model optimization.
- Include additional patient and hospital-related features.
- Enhance the application with interactive dashboards.
- Deploy the application for online access.

## 👩‍💻 Author

**Amina Navas**

*Data Science Enthusiast*

- 💼 LinkedIn: [Visit Profile](www.linkedin.com/in/amina-navas)
- 🐙 GitHub: [Visit Profile](https://github.com/Aminanavas99/)

---

<p align="center">
  ⭐ If you find this project interesting, don't forget to explore the repository!
</p>