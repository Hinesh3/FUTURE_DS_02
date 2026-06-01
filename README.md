📊 Customer Retention & Churn Analytics Dashboard
🚀 Future Interns – Data Science & Analytics Internship
Task 2: Customer Retention & Churn Analysis

📌 Project Overview
This project focuses on analyzing customer subscription data to uncover meaningful insights related to churn patterns, retention drivers, demographic characteristics, and service-level engagement.

Using Python (Pandas, Matplotlib, & Seaborn), professional data visualizations and dashboards were developed to transform raw customer data into actionable business insights that support strategic customer retention decision-making.

The analysis is designed to simulate a real-world SaaS or telecom analytics scenario where organizations monitor KPIs, identify churn risks, and optimize customer lifetime value (CLV).

🎯 Business Objectives
The primary objectives of this analysis were:

*   Analyze overall customer churn and retention rates
*   Identify high-risk customer segments (by contract, internet service, and payment method)
*   Evaluate tenure cohorts and first-year retention windows
*   Track the impact of support add-on services on customer loyalty
*   Discover billing and financial revenue at risk
*   Build client-ready static dashboard visualizations (saved as PNGs)
*   Generate actionable business recommendations to improve customer lifetime value

🛠️ Tools & Technologies Used
*   Python for core data analysis and dashboard script execution
*   Pandas & NumPy for data cleaning, transformation, and feature engineering
*   Matplotlib & Seaborn for dashboard development & visualizations
*   CSV Dataset as the raw telecom customer churn data source
*   GitHub for project documentation & version control

📂 Dataset Information
The dataset contains 7,043 customer records with 21 features covering demographics, services, account info, and churn status:

*   Customer ID & Churn Status (target)
*   Demographic Details (Gender, SeniorCitizen, Partner, Dependents)
*   Services Subscribed (Phone, MultipleLines, Internet, OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport, StreamingTV, StreamingMovies)
*   Account Information (Tenure, Contract type, PaperlessBilling, PaymentMethod, MonthlyCharges, TotalCharges)

📂 Project Structure
The repository structure is organized as follows:

```
FUTURE_DS_02/
|
|-- dataset/
|   |-- WA_Fn-UseC_-Telco-Customer-Churn.csv  # Raw customer churn dataset (7,043 rows)
|
|-- python_code/
|   |-- churn_analysis.py                        # Executable data analysis script
|
|-- images/
|   |-- dashboard_churn_analysis.png         # Customer Churn & Segment Analysis Dashboard
|   |-- dashboard_retention_lifetime.png     # Retention Drivers & CLV Dashboard
|
|-- report/
|   |-- Task_Report.md                       # Comprehensive data science report
|
|-- insights/
|   |-- key_insights.md                      # Key business insights summary
|
|-- requirements.txt                         # Streamlined dependency list
|-- README.md                                # GitHub documentation
```

🧹 Data Cleaning & Preprocessing
Before visualization, the dataset was cleaned and transformed using Python (Pandas).

Data Preparation Steps:

*   Validation: Inspected the dataset for any missing or null values (confirmed 11 null values in `TotalCharges` due to brand new customers with tenure = 0. Filled with the median charges).
*   Feature Engineering:
    *   Mapped SeniorCitizen: Converted binary (0/1) to readable labels ("No"/"Yes").
    *   Tenure Cohort Grouping: Binned customer tenure into cohorts (`0-12`, `13-24`, `25-36`, `37-48`, `49-60`, `60+` months).
    *   Calculated Churn Flags: Created a binary `Churn_Flag` (1 for Churn = Yes, 0 for Churn = No) for rate calculations.
*   Data Optimization: Handled numeric type conversions for `TotalCharges` seamlessly.

📊 Dashboard Visualizations
The script generates two professional dashboard images:

1. dashboard_churn_analysis.png
*   Churn by Contract Type (Grouped Bar Chart)
*   Charges vs Tenure Scatter (Scatter Plot)
*   Churn by Internet Service (Stacked Bar Chart)
*   Churn by Payment Method (Grouped Bar Chart)
*   Senior Citizen Churn (Grouped Bar Chart)
*   Overall Churn Distribution (Donut Chart)
*   Gender vs Churn (Grouped Bar Chart)
*   Partner/Dependents Churn Rate % (Grouped Bar Chart)
*   Churn Rate % by Contract (Bar Chart)

2. dashboard_retention_lifetime.png
*   Customers by Tenure Group (Bar Chart)
*   Churn Rate % by Tenure (Line Chart with Translucent Fill)
*   Paperless Billing Churn % (Bar Chart)
*   Service Adoption vs Churn % (Grouped Bar Chart)
*   Monthly Charges Distribution (Overlapping Histogram)
*   Total Charges Comparison (Box Plots)
*   Customer Lifetime Value Bubble Scatter (Bubble Scatter Plot)
*   Churn % by Other Services (Bar Chart)

💡 Key Insights
*   Month-to-Month High Risk: Month-to-month contracts are the #1 predictor of churn, exhibiting a **42.7%** churn rate, compared to just **11.3%** for one-year and **2.8%** for two-year terms.
*   Fiber Optic Value Gap: Fiber optic customers churn at **41.9%** (more than 2x the DSL churn rate of **19.0%**), suggesting service quality or high monthly pricing friction ($74 avg vs $61 retained average).
*   Electronic Check Friction: Paying by Electronic check generates the highest churn at **45.3%**, whereas automated payment options (Credit Card/Bank Transfer) keep churn low at **15-17%**.
*   First-Year Cohort Window: New customers in their first 12 months churn at **47.4%**, which drops linearly to just **6.6%** after 5+ years, making the first year the critical onboarding window.
*   Core Support Benefits: Subscribing to support services (Online Security, Tech Support) reduces churn to around **15%** (vs. **41%+** for those without these services).

🎯 KEY TAKEAWAYS
✔ Push customers toward annual/biennial contracts with meaningful migration incentives.
✔ Audit the fiber optic experience to address potential service quality or pricing friction.
✔ Incentivize auto-pay enrollment (bank transfer or credit card) with small discounts to reduce electronic check friction.
✔ Build a strong first-90-day onboarding check-in program for new customer cohorts.
✔ Bundle security, backup, and support services at a discount to improve customer stickiness.
✔ Create senior-specific plans with simplified pricing and priority support.

🚀 How to Run
Install dependencies:

pip install pandas numpy matplotlib seaborn

Run the analysis:

python python_code/churn_analysis.py

The terminal will display the full KPI report and print the 7 business insights, while the dashboard images (dashboard_churn_analysis.png & dashboard_retention_lifetime.png) will be automatically saved.
