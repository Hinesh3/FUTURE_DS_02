# Telco Customer Churn - Analysis Report

**Prepared by:** Hines  
**Date:** June 2026  
**Dataset:** Telco Customer Churn (Kaggle)  
**Tools:** Python, Pandas, Matplotlib, Seaborn, Plotly

---

## 1. Introduction

This report presents the findings from an exploratory analysis of customer churn in a telecom company. The dataset contains 7,043 customer records with information on demographics, services subscribed, contract details, billing, and whether the customer churned (left the company).

The purpose of this analysis is to understand what factors contribute to customer churn and provide actionable recommendations that a product or growth team could use to improve retention.

---

## 2. Data Overview

| Metric | Value |
|---|---|
| Total records | 7,043 |
| Features | 21 (including target) |
| Target variable | Churn (Yes/No) |
| Missing values | 11 (in TotalCharges) |
| Time period | Subscription data (tenure 0-72 months) |

**Feature categories:**
- **Demographics:** Gender, SeniorCitizen, Partner, Dependents
- **Services:** Phone, Internet (DSL/Fiber), Security, Backup, Support, Streaming
- **Account:** Tenure, Contract type, Billing method, Monthly and Total charges
- **Target:** Churn (Yes = left, No = stayed)

---

## 3. Data Cleaning

Steps taken:
1. Converted `TotalCharges` from string to numeric — 11 rows had blank values (all with tenure = 0). Filled with the median value.
2. Mapped `SeniorCitizen` from 0/1 to No/Yes for readability.
3. Created `TenureGroup` bins (0-12, 13-24, 25-36, 37-48, 49-60, 61-72 months).
4. Added binary `Churn_Flag` column for rate calculations.

No rows were dropped. All 7,043 records were retained for analysis.

---

## 4. Key Findings

### 4.1 Overall Churn

- **26.5%** of customers have churned (1,869 customers)
- **73.5%** are still active (5,174 customers)

This is a relatively high churn rate for a subscription business. Industry benchmarks for telecom typically range from 15-25%, so this company is on the higher end.

### 4.2 Contract Type (Strongest Predictor)

| Contract | Churn Rate | Customer Count |
|---|---|---|
| Month-to-month | **42.7%** | 3,875 |
| One year | 11.3% | 1,473 |
| Two year | 2.8% | 1,695 |

Month-to-month is by far the highest risk segment. Over half the customer base (55%) is on month-to-month, and they churn at 15x the rate of two-year customers.

### 4.3 Internet Service

| Service | Churn Rate |
|---|---|
| Fiber optic | **41.9%** |
| DSL | 19.0% |
| No internet | 7.4% |

Fiber optic customers churn at more than double the rate of DSL. This is counterintuitive — you'd expect premium customers to be more satisfied. This might indicate pricing issues or service quality problems.

### 4.4 Payment Method

| Method | Churn Rate |
|---|---|
| Electronic check | **45.3%** |
| Mailed check | 19.1% |
| Bank transfer (auto) | 16.7% |
| Credit card (auto) | 15.2% |

Electronic check stands out significantly. Auto-pay methods (bank transfer, credit card) have much lower churn, likely because they reduce friction and create inertia.

### 4.5 Tenure Effect

Churn is heavily concentrated in the first year:
- **0-12 months:** 47.4% churn rate
- **13-24 months:** 28.7%
- **61-72 months:** 6.6%

The relationship is nearly linear — every additional year reduces churn risk significantly. The first 12 months are the critical retention window.

### 4.6 Demographics

- **Gender:** Nearly identical churn rates (Male: 26.2%, Female: 26.9%). Gender is not a predictor.
- **Senior citizens:** 41.2% churn vs 23.6% for non-seniors. Significant difference.
- **Partners:** Customers with partners churn at 19.7% vs 32.9% without.
- **Dependents:** 15.5% churn with dependents vs 31.3% without.

### 4.7 Service Add-ons

Customers who subscribe to support services churn significantly less:
- **Online Security:** 14.6% (subscribed) vs 41.8% (not subscribed)
- **Tech Support:** 15.2% vs 41.7%
- **Online Backup:** 21.6% vs 39.9%
- **Device Protection:** 22.5% vs 39.1%

These services seem to either increase satisfaction or indicate more engaged customers.

### 4.8 Charges

- Churned customers pay **$74.44/month** on average (vs $61.27 for retained)
- But churned customers have lower total charges ($1,531 avg vs $2,555), because they leave sooner
- Estimated revenue at risk from churned base: **~$2.86M**

---

## 5. Customer Segments at Highest Risk

Based on the analysis, the highest-risk profile is:

> A customer on a **month-to-month contract**, paying via **electronic check**, subscribed to **fiber optic** internet, with **no add-on services** (no security, backup, or tech support), in their **first 12 months**, who is a **senior citizen without a partner**.

This combination pushes churn probability well above 60%.

---

## 6. Recommendations

### Short-term (0-3 months)
1. **Launch contract conversion campaigns** — Offer 10-15% discounts for switching from month-to-month to annual contracts
2. **Auto-pay incentives** — $5/month discount for customers who switch from electronic check to auto-pay

### Medium-term (3-6 months)
3. **First-year retention program** — Automated check-ins at 30, 60, 90, and 180 days for new customers
4. **Bundle promotions** — Offer security + backup + support package at a discounted rate
5. **Fiber optic service audit** — Investigate why fiber customers are twice as likely to churn

### Long-term (6-12 months)
6. **Senior customer program** — Simplified plans, dedicated support line, in-home setup assistance
7. **Predictive churn model** — Build a machine learning model using these features to proactively flag at-risk customers
8. **Win-back campaigns** — Target recently churned customers with competitive re-acquisition offers

---

## 7. Limitations

- The dataset doesn't include a time component (when customers joined/left), so true cohort analysis isn't possible
- No customer satisfaction scores or complaint data
- No information about competitors or market conditions
- The analysis is descriptive, not predictive — correlation doesn't imply causation

---

## 8. Conclusion

The Telco company has a churn problem that is concentrated in specific, identifiable segments. Month-to-month contract customers, electronic check payers, and fiber optic users are the primary groups driving the 26.5% overall churn rate.

The good news is that these are actionable segments. Contract conversion, auto-pay incentives, and a strong first-year onboarding program could realistically bring churn down to the 18-20% range, which would translate to retaining an additional 450-600 customers annually.

The data clearly shows that engaged customers who use support services and commit to longer contracts are significantly less likely to leave. The strategy should focus on moving more customers into that engaged segment.

---

*This analysis was completed as part of the Future Interns Data Science & Analytics Internship (Task 2).*
