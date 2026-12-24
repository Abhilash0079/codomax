# House Price Prediction System

An end-to-end machine learning web application that predicts house prices from property features using **Linear Regression** and a **Streamlit** UI—built on a messy 10,000+ row housing dataset.

## Live Demo
Try the deployed web app here: [House Price Prediction App]https://codomax-s8d3dm4syh3hiltafkj2yj.streamlit.app/

## Objectives
- Clean and preprocess a noisy dataset (remove duplicates, fix mixed string/numeric types, standardize categorical text, handle impossible values and outliers, and impute missing values)
- Perform Exploratory Data Analysis (EDA) to uncover key price drivers and correlations
- Build a Scikit-learn `Pipeline` with `ColumnTransformer` (`StandardScaler` + `OneHotEncoder`) and train a **Linear Regression** model
- Evaluate model performance using **R² Score**, **MAE**, and **RMSE**
- Serialize the full pipeline with `joblib` (`house_price_model.pkl`) and build an interactive **Streamlit** app (`app.py`) for real-time predictions

## Dataset Overview
- **Raw file:** `house_data.csv` (10,350 rows × 14 columns, including duplicates, missing values across 9 columns, mixed string/numeric formats, inconsistent casing/whitespace, and extreme outliers)
- **Cleaned file:** `cleaned_house_data.csv` (10,089 rows, 0 missing values, engineered `house_age` feature)

## Visualizations
### EDA Overview
![EDA Overview](screenshots/eda_overview.png)

### Actual vs. Predicted Prices
![Actual vs Predicted](screenshots/actual_vs_predicted.png)

## Tools Used
- Python
- Pandas & NumPy
- Scikit-learn (`Pipeline`, `ColumnTransformer`, `StandardScaler`, `OneHotEncoder`, `LinearRegression`)
- Joblib
- Matplotlib
- Streamlit

## How to Run Locally
1. Clone this repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt