# 🎓 Udemy Course Popularity Predictor

## A Machine Learning–powered web application built using Python, Scikit-learn, and Streamlit to predict the number of subscribers a Udemy course may receive based on its characteristics such as pricing, ratings, reviews, and course structure.

# 📌 Project Overview

## Online learning platforms like Udemy host thousands of courses, making it difficult for instructors to understand what factors drive course popularity.
## This project analyzes Udemy Finance & Accounting course data and builds a predictive model to estimate subscriber count.

# The final solution includes:

- ## Exploratory Data Analysis (EDA)

- ## Feature selection and preprocessing

- ## Machine Learning model training

- ## Model evaluation

- ## Interactive Streamlit web application

# 🎯 Objectives

- ## Analyze factors influencing course popularity

- ## Build a regression model to predict subscriber count

- ## Evaluate model performance using appropriate metrics

- ## Deploy the model using a user-friendly web interface

# 🗂️ Dataset Description

## The dataset contains Udemy Finance & Accounting courses with features such as:

- ## is_paid – Whether the course is paid or free

- ## rating – Average course rating

- ## num_reviews – Number of reviews

- ## num_published_lectures – Total lectures

- ## num_published_practice_tests – Practice tests included

- ## discount_price__amount – Discounted price

- ## price_detail__amount – Original price

- ## num_subscribers – Target variable

# 🔍 Exploratory Data Analysis (EDA)

## Key analyses performed:

- ## Distribution of ratings and prices

- ## Paid vs free course comparison

- ## Relationship between reviews and subscribers

- ## Impact of pricing and discounts

- ## Course length vs popularity

- ## Time-based trend analysis

- ## Correlation heatmap

# 📊 Major Insight:

## Number of reviews is the strongest predictor of subscriber count.

# 🧠 Feature Selection

## Final features used for modeling:

- ### is_paid
- ### rating
- ### num_reviews
- ### num_published_lectures
- ### num_published_practice_tests
- ### discount_price__amount
- ### price_detail__amount

# Dropped:

- ## IDs, timestamps, and constant-value columns

- ## Highly redundant or non-informative features

# 🤖 Machine Learning Model

- ## Model Used: Random Forest Regressor

- ## Why Random Forest?

    - ## Handles non-linear relationships

    - ## Robust to outliers

    - ## Performs well on real-world tabular data

# Model Evaluation Metrics

- ## R² Score: ~0.68

- ## Mean Squared Error (MSE): Evaluated on test data

## 📈 An Actual vs Predicted Subscribers plot is used to visualize performance. 

# 🌐 Streamlit Web Application

## An interactive web app allows users to:

- ## Enter course details using sliders and inputs

- ## Predict expected subscriber count

- ## View model performance visualization

# Key UI Features

- ## Colorful and professional design

- ## Sidebar input controls

- ## Prediction result card

- ## Actual vs Predicted performance plot

- ## Clean and responsive layout

# 🛠️ Project Workflow

## 1. Data Collection
## 2. Data Cleaning & Preprocessing
## 3. Exploratory Data Analysis (EDA)
## 4. Feature Selection
## 5. Model Training
## 6. Model Evaluation
## 7. Model Saving (Pickle)
## 8. Streamlit App Development
## 9. Deployment

# 📂 Project Structure

Udemy_Course_Predictor/
│
├── app.py                     # Streamlit application
├── model.pkl                  # Trained ML model
├── features.pkl               # Feature list
├── evaluation_data.pkl        # Actual vs predicted data
├── cleaned_udemy_data.csv     # Cleaned dataset
├── README.md                  # Project documentation
└── Udemy_Project.ipynb        # Analysis & training notebook


# 🧪 Model Deployment Notes

- ## No imputer is required during inference since all inputs are controlled via UI

- ## Feature order consistency is maintained using features.pkl

- ## Predictions are generated in real time


# 📈 Results & Conclusion

- ## Engagement-related features (reviews) have the highest impact on popularity

- ## Pricing alone does not determine success

- ## The model achieves strong real-world performance

- ## The deployed app provides an intuitive way to explore predictions

# 🚀 Future Enhancements

- ## Add NLP features using course titles

- ## Include instructor-level data

- ## Improve predictions using XGBoost

- ## Deploy on Streamlit Cloud

- ## Add confidence intervals for predictions

# 👤 Author

## Shantanu Deshmukh

### Developed with ❤️ using Machine Learning & Streamlit
