from pathlib import Path
import numpy as np
import pandas as pd


OUTPUT_PATH = Path(__file__).resolve().parents[1] / "data" / "credit_risk_synthetic.csv"


def generate_credit_risk_data(n_rows: int = 500, random_seed: int = 42) -> pd.DataFrame:
    """
    Generate a synthetic credit risk dataset.

    The dataset is not real banking data. It is created for learning and portfolio purposes.
    """
    rng = np.random.default_rng(random_seed)

    customer_id = np.arange(1, n_rows + 1)
    age = rng.integers(21, 66, size=n_rows)
    monthly_income = rng.integers(18000, 90001, size=n_rows)
    loan_amount = rng.integers(20000, 800001, size=n_rows)
    loan_term_months = rng.choice([12, 24, 36, 48, 60, 72], size=n_rows, p=[0.10, 0.18, 0.28, 0.22, 0.17, 0.05])
    existing_loans = rng.choice([0, 1, 2, 3], size=n_rows, p=[0.42, 0.33, 0.18, 0.07])
    late_payments_last_12m = rng.choice([0, 1, 2, 3, 4], size=n_rows, p=[0.58, 0.20, 0.12, 0.07, 0.03])
    credit_utilization = np.round(rng.uniform(0.05, 0.98, size=n_rows), 2)
    employment_years = rng.integers(0, 31, size=n_rows)
    savings_balance = rng.integers(0, 500001, size=n_rows)

    loan_purpose = rng.choice(
        ["car", "home_improvement", "education", "consumer", "debt_consolidation"],
        size=n_rows,
        p=[0.22, 0.19, 0.12, 0.24, 0.23],
    )

    # Create a simple risk logic to simulate realistic-looking defaults
    risk_points = (
        (monthly_income < 30000).astype(int) * 2
        + (loan_amount > 400000).astype(int) * 1
        + (existing_loans >= 2).astype(int) * 1
        + (late_payments_last_12m >= 2).astype(int) * 3
        + (credit_utilization > 0.70).astype(int) * 2
        + (employment_years < 2).astype(int) * 1
        + (savings_balance < 30000).astype(int) * 1
        + np.isin(loan_purpose, ["consumer", "debt_consolidation"]).astype(int) * 1
    )

    # Convert risk points into probability of default
    probability_of_default = np.clip(0.03 + risk_points * 0.05, 0.03, 0.75)
    defaulted = rng.binomial(1, probability_of_default)

    df = pd.DataFrame(
        {
            "customer_id": customer_id,
            "age": age,
            "monthly_income": monthly_income,
            "loan_amount": loan_amount,
            "loan_term_months": loan_term_months,
            "existing_loans": existing_loans,
            "late_payments_last_12m": late_payments_last_12m,
            "credit_utilization": credit_utilization,
            "employment_years": employment_years,
            "savings_balance": savings_balance,
            "loan_purpose": loan_purpose,
            "defaulted": defaulted,
        }
    )

    return df


if __name__ == "__main__":
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    dataset = generate_credit_risk_data()
    dataset.to_csv(OUTPUT_PATH, index=False)
    print(f"Dataset saved to: {OUTPUT_PATH}")
    print(dataset.head())
