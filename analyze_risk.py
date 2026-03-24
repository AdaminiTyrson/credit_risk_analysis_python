from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "credit_risk_synthetic.csv"
OUTPUTS_DIR = BASE_DIR / "outputs"


def load_data(path: Path) -> pd.DataFrame:
    """Load CSV data into a pandas DataFrame."""
    return pd.read_csv(path)


def validate_data(df: pd.DataFrame) -> None:
    """Print basic validation checks."""
    print("=== DATA VALIDATION ===")
    print(f"Rows, columns: {df.shape}")
    print("\nColumns:")
    print(df.columns.tolist())
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nDefault rate:")
    print(round(df["defaulted"].mean() * 100, 2), "%")


def add_income_group(df: pd.DataFrame) -> pd.DataFrame:
    """Create income bands for segmentation."""
    bins = [0, 30000, 50000, 70000, float("inf")]
    labels = ["Low income", "Lower-middle", "Upper-middle", "High income"]
    df["income_group"] = pd.cut(df["monthly_income"], bins=bins, labels=labels, right=False)
    return df


def calculate_risk_score(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create a simple rule-based risk score.

    This is not a real banking model.
    It is a transparent scoring example for a portfolio project.
    """
    score = 0
    score += (df["monthly_income"] < 30000).astype(int) * 2
    score += (df["loan_amount"] > 400000).astype(int) * 1
    score += (df["existing_loans"] >= 2).astype(int) * 1
    score += (df["late_payments_last_12m"] >= 2).astype(int) * 3
    score += (df["credit_utilization"] > 0.70).astype(int) * 2
    score += (df["employment_years"] < 2).astype(int) * 1
    score += (df["savings_balance"] < 30000).astype(int) * 1
    score += df["loan_purpose"].isin(["consumer", "debt_consolidation"]).astype(int) * 1

    df["risk_score"] = score

    def classify(score_value: int) -> str:
        if score_value <= 2:
            return "Low risk"
        elif score_value <= 5:
            return "Medium risk"
        return "High risk"

    df["risk_segment"] = df["risk_score"].apply(classify)
    return df


def print_summary(df: pd.DataFrame) -> None:
    """Print descriptive statistics and grouped default rates."""
    print("\n=== SUMMARY STATISTICS ===")
    print(df.select_dtypes(include="number").describe())

    print("\n=== DEFAULT RATE BY INCOME GROUP ===")
    print((df.groupby("income_group", observed=False)["defaulted"].mean() * 100).round(2))

    print("\n=== DEFAULT RATE BY LOAN PURPOSE ===")
    print((df.groupby("loan_purpose")["defaulted"].mean() * 100).round(2))

    print("\n=== DEFAULT RATE BY RISK SEGMENT ===")
    print((df.groupby("risk_segment")["defaulted"].mean() * 100).round(2))


def create_charts(df: pd.DataFrame) -> None:
    """Create and save simple charts."""
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    # 1) Age distribution
    plt.figure(figsize=(8, 5))
    plt.hist(df["age"], bins=12, edgecolor="black")
    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Number of customers")
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "age_distribution.png")
    plt.close()

    # 2) Default rate by income group
    income_default = df.groupby("income_group", observed=False)["defaulted"].mean() * 100
    plt.figure(figsize=(8, 5))
    income_default.plot(kind="bar")
    plt.title("Default Rate by Income Group")
    plt.xlabel("Income group")
    plt.ylabel("Default rate (%)")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "default_rate_by_income_group.png")
    plt.close()

    # 3) Default rate by loan type
    purpose_default = df.groupby("loan_purpose")["defaulted"].mean() * 100
    plt.figure(figsize=(8, 5))
    purpose_default.plot(kind="bar")
    plt.title("Default Rate by Loan Purpose")
    plt.xlabel("Loan purpose")
    plt.ylabel("Default rate (%)")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "default_rate_by_loan_type.png")
    plt.close()

    # 4) Risk score distribution
    plt.figure(figsize=(8, 5))
    plt.hist(df["risk_score"], bins=range(df["risk_score"].min(), df["risk_score"].max() + 2), edgecolor="black")
    plt.title("Risk Score Distribution")
    plt.xlabel("Risk score")
    plt.ylabel("Number of customers")
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "risk_score_distribution.png")
    plt.close()


def final_interpretation(df: pd.DataFrame) -> None:
    """Print human-readable business conclusions."""
    income_default = (df.groupby("income_group", observed=False)["defaulted"].mean() * 100).round(2)
    purpose_default = (df.groupby("loan_purpose")["defaulted"].mean() * 100).round(2)
    segment_default = (df.groupby("risk_segment")["defaulted"].mean() * 100).round(2)

    print("\n=== FINAL INTERPRETATION ===")
    print("- Lower income groups tend to have higher default rates.")
    print("- Customers with more late payments and higher credit utilization usually receive higher risk scores.")
    print("- Loan purpose matters: consumer and debt consolidation loans are often riskier in this synthetic dataset.")
    print("- The simple risk score creates a visible separation between low-, medium- and high-risk segments.")
    print("\nTop values:")
    print("\nIncome groups:\n", income_default)
    print("\nLoan purposes:\n", purpose_default)
    print("\nRisk segments:\n", segment_default)


if __name__ == "__main__":
    df = load_data(DATA_PATH)
    validate_data(df)
    df = add_income_group(df)
    df = calculate_risk_score(df)
    print_summary(df)
    create_charts(df)
    final_interpretation(df)
    print(f"\nCharts saved to: {OUTPUTS_DIR}")
