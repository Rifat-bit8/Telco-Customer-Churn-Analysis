# Telco Customer Churn Analysis

## 1. Project Overview
This project analyzes customer churn in a telecommunications company using Python and data analytics techniques.

The main objective is to understand why customers leave and identify customer groups that may need retention support.

## 2. Business Questions
1. Which customer segments have the highest churn rates?
2. How can the company identify high-risk customers and improve customer retention?

## 3. Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Google Colab

## 4. Dataset
**Dataset Name:** Telco Customer Churn

**Total Records:** 7,043 customers

**Original Features:** 21 columns

The dataset contains customer information, services, contract details, payment methods, monthly charges, and churn status.

## 5. Data Cleaning
- Checked missing values and duplicate records.
- Converted TotalCharges into numeric format.
- Filled 11 missing TotalCharges values with zero because those customers had zero tenure.
- Created additional features for analysis.

## 6. Business Analysis
### Business Problem 1: Customer Churn Analysis
Analyzed churn rates based on:
- Contract type
- Internet service
- Payment method
- Customer tenure
- Technical support

### Business Problem 2: Customer Risk Analysis
Developed a rule-based customer risk score using five customer characteristics to group customers into Low, Medium, and High Risk categories.

## 7. Key Findings
- Overall churn rate: 26.54%
- Month-to-month contract churn rate: 42.71%
- Fiber optic customer churn rate: 41.89%
- Electronic check customer churn rate: 45.29%

## 8. Interactive Dashboard
The Streamlit dashboard provides:
- Customer KPI metrics
- Interactive filters
- Churn distribution
- Contract and internet service analysis
- Payment method analysis
- Tenure analysis
- Customer risk analysis

## 9. Recommendations
- Focus on retaining new customers.
- Improve customer support services.
- Review retention strategies for month-to-month customers.
- Investigate customer dissatisfaction among fiber optic users.
- Encourage suitable automatic payment options.

## 10. Disclaimer
The risk score is a rule-based screening approach based on historical customer characteristics. It is not a trained machine-learning prediction model. Historical associations do not prove causation.
