# 📊 Marketing Analytics & ROI Prediction Dashboard

<div align="center">

**An end-to-end marketing analytics & machine learning project built with Python, Streamlit, and Scikit-learn**

[🔗 Live Demo](https://marketing-analytics-dashboard-first.streamlit.app/) · [📁 Dataset](https://www.kaggle.com/) · [📄 Project Report](#)

</div>

---

## 📸 Dashboard Preview

![Dashboard Overview](assets/dashboard_overview.png)

![ROI vs Acquisition Cost](assets/roi_tradeoff_scatter.png)

![ROI Prediction UI](assets/roi_prediction_ui.png)

---

## 🚀 Project Overview

This project is a **production-style marketing analytics dashboard** that combines **data analysis, visualization, and machine learning** into a single interactive application.

It helps answer real business questions such as:

* Which marketing channels generate the best ROI?
* Where is money being wasted?
* Can we *predict* ROI for a new campaign before launch?

> The project intentionally uses a **synthetic dataset** to emphasize **correct analytics thinking, honest ML evaluation, and interpretability**.

---

## 🎯 Key Objectives

* Analyze campaign performance using industry-standard KPIs
* Visualize **ROI vs Acquisition Cost trade-offs**
* Identify high-performing and inefficient campaigns
* Introduce regression-based ML for ROI prediction
* Build an **interactive decision-support dashboard**

---

## 🧾 Dataset

* **Source:** Kaggle (Synthetic Marketing Campaign Dataset)
* **Records:** ~200,000 rows
* **Time Span:** 2 years
* **Nature:** Fully synthetic / fictional

### Key Features

* `Campaign_Type`
* `Channel_Used`
* `Acquisition_Cost`
* `ROI`
* `Clicks`
* `Impressions`
* `Engagement_Score`
* `Date`

> ⚠️ Since the dataset is synthetic, relationships between features and ROI are intentionally weak. This allows realistic evaluation of ML limitations rather than artificial accuracy.

---

## 🧱 Architecture & Analytics Pipeline

```text
CSV Data Source
      ↓
Data Cleaning & Type Conversion
      ↓
Exploratory Data Analysis (KPIs)
      ↓
Channel & Campaign Performance Analysis
      ↓
Trade-off Analysis (ROI vs Cost)
      ↓
Machine Learning (Regression Models)
      ↓
Model Evaluation & Interpretability
      ↓
Interactive ROI Prediction UI
```

---

## 📊 Dashboard Features

### 🔹 Interactive Filters

* Channel-based filtering
* Date range selection

### 🔹 Key Performance Indicators (KPIs)

* Average ROI
* Average Conversion Rate
* Average Acquisition Cost

### 🔹 Visual Analytics

* ROI by Channel
* Acquisition Cost by Channel
* Acquisition Cost by Campaign Type
* ROI vs Acquisition Cost scatter plot
* Decision quadrants using median reference lines

---

## 📈 Trade-off Analysis

The **ROI vs Acquisition Cost scatter plot** highlights four strategic regions:

| Quadrant             | Interpretation            |
| -------------------- | ------------------------- |
| High ROI · Low Cost  | ⭐ Best campaigns to scale |
| High ROI · High Cost | Profitable but expensive  |
| Low ROI · Low Cost   | Needs optimization        |
| Low ROI · High Cost  | ❌ Candidates for removal  |

This enables **data-driven budget allocation decisions** rather than intuition-based marketing.

---

## 🤖 Machine Learning Component

### 🔍 Problem Framing

* **Type:** Regression
* **Target Variable:** ROI
* **Goal:** Predict ROI using campaign cost and engagement metrics

### 📌 Features Used

* Acquisition_Cost
* Clicks
* Impressions
* Engagement_Score

### 🧠 Models Implemented

* Linear Regression (baseline)
* Ridge Regression (with feature scaling)

### 📏 Evaluation Metrics

* **R² Score** (explanatory power)
* **MAE** (average prediction error)

### 📉 Key ML Insight

The model achieves **low R² (~0)**, indicating weak linear relationships between features and ROI — an expected outcome for synthetic data.

> This reinforces the importance of **feature engineering, model selection, and interpretability** in real-world ML projects.

---

## 🔍 Model Interpretability

* Ridge regression coefficients were analyzed to understand feature influence
* No single feature dominated ROI prediction
* Coefficient analysis explains the model’s limited performance

This step emphasizes **understanding model behavior over metric chasing**.

---

## 🔮 Interactive ROI Prediction

Users can input campaign parameters:

* Acquisition Cost
* Clicks
* Impressions
* Engagement Score

The trained ML model predicts ROI **in real time**, demonstrating:

* ML deployment inside a Streamlit app
* End-to-end ML workflow
* Practical decision-support tooling

> Predictions should be interpreted **directionally**, not as exact forecasts.

---

## 🛠 Tech Stack

| Category         | Tools             |
| ---------------- | ----------------- |
| Language         | Python            |
| Data Analysis    | Pandas, NumPy     |
| Visualization    | Streamlit, Altair |
| Machine Learning | Scikit-learn      |
| Deployment Ready | Streamlit Cloud   |

---

## ▶️ How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📌 Key Learnings

* End-to-end analytics workflow
* KPI-driven business analysis
* Trade-off visualization & decision logic
* ML model training and evaluation
* Handling weak signals in data
* Honest interpretation of ML results

---

## 🔮 Future Enhancements

* Replace synthetic data with real-world marketing datasets
* Feature engineering (CTR, CPC, CPM)
* Non-linear models (Random Forest, XGBoost)
* Explainability tools (SHAP)
* Public deployment

---

## 🧠 Resume-Ready Summary

> Built an interactive marketing analytics dashboard with KPI tracking, trade-off analysis, and a regression-based ROI prediction model using Streamlit, Pandas, and Scikit-learn.

---

## 👤 Author

**Pratham**
Aspiring Data Scientist · Full-Stack Analytics Projects

---

⭐ *If you found this project useful, consider giving it a star!*
