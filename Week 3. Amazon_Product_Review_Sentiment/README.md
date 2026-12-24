# Amazon Product Review Sentiment Analysis

An end-to-end machine learning project that classifies Amazon product reviews as **Positive** or **Negative** using NLP preprocessing, TF-IDF feature extraction, and Logistic Regression—built specifically to handle an imbalanced dataset.

## Objectives
- Clean and preprocess raw review text (remove duplicates, drop missing reviews, lowercase, strip punctuation/extra spaces)
- Handle class imbalance (~78% Positive vs. ~22% Negative) using a **stratified train/test split** and `class_weight="balanced"`
- Convert cleaned text into numerical features using **TF-IDF (`TfidfVectorizer`)**
- Train a **Logistic Regression** classifier with Scikit-learn
- Evaluate performance with **Accuracy**, **F1-Score**, a **Classification Report**, and a **Confusion Matrix**
- Predict sentiment and confidence scores on brand-new product reviews

## Dataset Overview
- **Raw file:** `amazon_reviews.csv` (2,420 rows × 5 columns, including 20 duplicate rows and 18 missing `review_text` entries)
- **Cleaned file:** `cleaned_revies_data.csv`
- **Class Distribution:** ~78.1% Positive (`1`) vs. ~21.9% Negative (`0`)
- **Columns:** `review_id`, `product`, `rating`, `review_text`, `sentiment`

## Evaluation Visualization
### Confusion Matrix
![Confusion Matrix](screenshots/confusion_matrix.png)

## Tools Used
- Python
- Pandas & NumPy
- Scikit-learn (`train_test_split`, `TfidfVectorizer`, `LogisticRegression`, evaluation metrics)
- Matplotlib
- Jupyter Notebook / Google Colab

## How to Run
1. Clone this repository.
2. Run the data cleaning notebook to generate `cleaned_reviews_data.csv`.
3. Open and run the feature extraction, training, and evaluation notebook (Step 3 & Step 4) to view metrics, save `confusion_matrix.png`, and test new reviews.