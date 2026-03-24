# Credit Risk Analysis in Python

A beginner-friendly portfolio project focused on **credit risk analysis** using a **synthetic dataset**.

The goal of this project is to show:
- data loading and validation
- exploratory data analysis
- simple risk segmentation
- visualisation of findings
- interpretation of results in business language

This project is suitable as a **GitHub portfolio project** for junior data analyst / junior risk analyst roles.

## Project structure

```text
credit-risk-analysis-python/
│
├── data/
│   └── credit_risk_synthetic.csv
├── outputs/
│   ├── age_distribution.png
│   ├── default_rate_by_income_group.png
│   ├── default_rate_by_loan_type.png
│   └── risk_score_distribution.png
├── src/
│   ├── generate_dataset.py
│   └── analyze_risk.py
├── requirements.txt
└── README.md
```

## Dataset

The dataset is **synthetic**, which means it was generated for demonstration purposes.  
It contains simplified information often connected with credit risk analysis:

- `customer_id`
- `age`
- `monthly_income`
- `loan_amount`
- `loan_term_months`
- `existing_loans`
- `late_payments_last_12m`
- `credit_utilization`
- `employment_years`
- `savings_balance`
- `loan_purpose`
- `defaulted`

## Project goal

The main goal is to explore which customer segments look riskier and how selected variables relate to default risk.

## What the analysis does

1. Loads the dataset
2. Checks shape, columns and missing values
3. Creates summary statistics
4. Creates income groups
5. Builds a simple **rule-based risk score**
6. Calculates default rates across selected segments
7. Saves charts into the `outputs/` folder
8. Prints a final interpretation

## Tools used

- Python
- pandas
- matplotlib

## How to run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate the dataset
```bash
python src/generate_dataset.py
```

### 3. Run the analysis
```bash
python src/analyze_risk.py
```

## Example insights

This analysis typically shows that higher default risk is associated with:
- lower income
- more late payments
- higher credit utilization
- lower savings
- debt consolidation / consumer loan purposes

## What I learned

- how to structure a small analysis project
- how to clean and validate data
- how to create useful business-oriented charts
- how to translate technical findings into simple conclusions

## Why this project is useful in a portfolio

It demonstrates:
- analytical thinking
- practical Python data work
- business interpretation
- ability to explain results clearly
