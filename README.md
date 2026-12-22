🏥 Patient Waiting Time Prediction
📌 Project Overview
Patient Waiting Time Prediction is a Machine Learning project designed to predict the estimated waiting time of patients in a hospital.

The application helps hospitals estimate patient waiting times based on relevant input details, supporting better patient flow management and an improved healthcare experience.
🎯 Project Objectives
- Predict the estimated waiting time of patients.
- Apply Machine Learning techniques to healthcare data.
- Provide an easy-to-use interface for entering patient and hospital information.
- Support better hospital resource and patient flow management.
🛠️ Technologies Used
- Programming Language: Python
- Machine Learning: Scikit-learn
- Data Processing: Pandas, NumPy
- Data Visualization: Matplotlib, Seaborn
- Web Application: Streamlit
- Model Serialization: Pickle
## 🤖 Machine Learning

Three Machine Learning algorithms were implemented and evaluated to predict patient waiting time:

- **Linear Regression**
- **Decision Tree Regressor**
- **Random Forest Regressor**

The models were compared based on their prediction performance, and **Linear Regression achieved the best performance** among the three algorithms.

The best-performing trained model and feature-column information are saved as `.sav` files and loaded into the Streamlit application to generate predictions.

### Model Comparison

| Algorithm | Performance |
|---|---|
| Linear Regression | Best Performing Model |
| Decision Tree Regressor | Evaluated |
| Random Forest Regressor | Evaluated |


✨ Key Features
- User-friendly Streamlit interface.
- Patient and hospital information input.
- Machine Learning-based waiting time prediction.
- Displays the predicted waiting time.
- Simple and interactive application.
📂 Project Structure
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
⚙️ Installation and Setup
1. Clone the repository
git clone YOUR_GITHUB_REPOSITORY_URL
2. Navigate to the project directory
cd "Patient Waiting Time Prediction"
3. Create a virtual environment
python -m venv .venv
4. Activate the virtual environment

Windows:
.venv\Scripts\activate
5. Install the required dependencies
pip install -r requirements.txt
6. Run the Streamlit application
streamlit run Prediction/waiting_time_prediction.py
📊 Dataset
The project uses hospital waiting time data for training and developing the prediction model.
🚀 Future Improvements
- Improve prediction accuracy through model optimization.
- Include additional patient and hospital-related features.
- Enhance the application with interactive dashboards.
- Deploy the application for online access.
👩‍💻 Author
Amina Navas

Data Scientist

LinkedIn

GitHub

⭐ If you find this project interesting, feel free to explore the repository!
