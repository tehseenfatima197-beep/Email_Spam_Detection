
# Mail Spam Detection

## Project Overview
Mail Spam Detection is a Machine Learning project that identifies whether an email message is Spam or Ham (Legitimate).

## Features
- Detects spam and legitimate email messages.
- Uses TF-IDF for text feature extraction.
- Uses a trained Naive Bayes classification model.
- Provides instant predictions through a Streamlit web interface.
- Simple and user-friendly interface.

## Technologies Used
- Python
- Machine Learning
- Naive Bayes
- TF-IDF Vectorization
- Scikit-learn
- Joblib
- Streamlit

## Project Files
- app.py - Main Streamlit application.
- spam_model.pkl - Trained machine learning model.
- tfidf_vectorizer.pkl - Saved TF-IDF vectorizer.
- requirements.txt - Required Python libraries.

## How to Run Locally

1. Install the required libraries:

   pip install -r requirements.txt

2. Run the application:

   streamlit run app.py

## Project Purpose
The purpose of this project is to demonstrate how Machine Learning can be used to classify email messages and identify unwanted spam messages.
