# 🏦 Fintech 90-Day Customer Churn Prediction

An end-to-end machine learning pipeline built to predict whether a fintech customer will churn within the next **90 days** using historical behavioral, transactional, and engagement data.

---

## 📌 Project Overview

Retaining existing customers in financial technology is significantly more cost-effective than acquiring new ones. This project analyzes **100,000 customer records** (split into **80,000 training** and **20,000 testing** samples) to identify early warning signs of account attrition, quantify churn probabilities, and segment users into actionable retention risk tiers.

### Key Objectives

1. **Exploratory Data Analysis (EDA):** Uncover behavioral drop-offs, class imbalance ratios, tenure cliffs, and missing-value signals.
2. **Feature Engineering:** Create fintech-specific velocity, balance drain, and payment friction ratios.
3. **Model Development:** Train the classification ML models like logistic random forest and extra tree models.
4. **Comprehensive Evaluation:** Assess performance using **Accuracy, Precision, Recall, F1-Score, ROC-AUC, and PR-AUC**.
5. **Churn Risk Identification:** Segment customers into **Low, Medium, and High Risk** tiers with SHAP-based explainability for targeted retention campaigns.

## 📊 Dataset & Splitting Strategy

- **Total Records:** 100,000 customers (`1 Lakh` rows)
- **Training Set:** 80,000 rows (`80%`)
- **Testing Set:** 20,000 rows (`20%`)
- **Target Variable:** `churn_90d` (`1` = Churned within 90 days, `0` = Retained)
- **Validation Strategy:** Stratified 80/20 split (and 5-Fold Stratified Cross-Validation) to preserve the exact minority churn class distribution and prevent data leakage.

---

## 📈 Model Evaluation Metrics

Because fintech churn datasets are naturally imbalanced, models are evaluated across six complementary metrics on the **20,000-row holdout test set**:

- **PR-AUC (Primary Metric):** Evaluates precision-recall trade-offs on the minority churn class without being skewed by true negatives.
- **ROC-AUC:** Measures overall ranking discrimination across all probability thresholds.
- **Recall (Sensitivity):** Percentage of actual churners successfully caught before leaving.
- **Precision:** Percentage of flagged high-risk users who actually intended to churn (controls marketing budget waste).
- **F1-Score:** Harmonic mean of Precision and Recall.
- **Accuracy:** Overall classification correctness.

## 🎯 Customer Churn Risk Identification

Predicted probabilities (`0.0` to `1.0`) are mapped into three operational segments for CRM & retention teams:

| Risk Tier          | Probability Range | Recommended Retention Action                                                   |
| :----------------- | :---------------: | :----------------------------------------------------------------------------- |
| 🔴 **High Risk**   |     `> 0.80`      | Immediate fee waivers, targeted cashback offers, or priority support outreach. |
| 🟡 **Medium Risk** |   `0.40 – 0.80`   | Automated in-app nudges, reward point reminders, and auto-pay setup prompts.   |
| 🟢 **Low Risk**    |     `< 0.40`      | Standard engagement; exclude from costly promotional incentives.               |

---

## 🚀 Quickstart

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Training & Evaluation Pipeline

py -m streamlit run app.py

---

## 📦 Tech Stack

- **Language:** Python 3.10+
- **Data Manipulation:** Pandas, NumPy, EDA
- **Machine Learning:** Scikit-Learn
