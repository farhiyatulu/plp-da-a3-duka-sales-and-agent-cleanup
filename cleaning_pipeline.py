"""Cleaning pipeline for the agent transaction data.

Run directly (python cleaning_pipeline.py) to write outputs/agent_transactions_clean.csv,
or import clean_agent_data() from a notebook.
Raw files are produced by generate_data.py and are not committed to git.
"""
import numpy as np
import pandas as pd

OUTLIER_AMOUNT = 250_000
VALID_TYPES = {"Deposit", "Withdrawal"}


def load_raw(txn_path="agent_transactions.csv", agent_path="agents.csv"):
    """Read everything as text so nothing is silently converted (e.g. 'N/A' -> NaN)."""
    txns = pd.read_csv(txn_path, dtype=str, keep_default_na=False)
    agents = pd.read_csv(agent_path, dtype=str, keep_default_na=False)
    return txns, agents


def clean_agent_data(txns, agents, outlier_amount=OUTLIER_AMOUNT):
    """Return (clean_df, log_df). Every step records how many rows it touched."""
    log = []

    def record(step, rows_before, rows_after, affected, note):
        log.append({"step": step, "rows_before": rows_before, "rows_after": rows_after,
                    "rows_affected": affected, "decision": note})

    df = txns.copy()

    # 1. Uniqueness: keep the first occurrence of each txn_id
    before = len(df)
    df = df.drop_duplicates(subset="txn_id", keep="first").copy()
    record("Remove duplicate transactions", before, len(df), before - len(df),
           "Dropped repeated txn_id, kept first occurrence")

    # 2. Consistency: strip spaces, unify case
    raw_types = df["txn_type"].copy()
    df["txn_type"] = df["txn_type"].str.strip().str.lower().str.capitalize()
    changed = int((raw_types != df["txn_type"]).sum())
    assert set(df["txn_type"]) <= VALID_TYPES, "unexpected txn_type after cleaning"
    record("Standardise txn_type", len(df), len(df), changed,
           "Stripped whitespace and unified case; 5 spellings -> 2 categories")

    # 3. Completeness / validity: blank and 'N/A' -> NaN, flagged, never imputed
    cleaned_amount = df["amount"].str.strip().replace({"N/A": np.nan, "": np.nan})
    df["amount"] = pd.to_numeric(cleaned_amount, errors="coerce").astype(float)
    df["amount_missing"] = df["amount"].isna()
    record("Flag missing / invalid amount", len(df), len(df), int(df["amount_missing"].sum()),
           "Blank and 'N/A' -> NaN, amount_missing=True; not imputed, excluded from value summaries")

    # 4. Validity: two date formats -> datetime
    slashed = int(df["txn_date"].str.contains("/").sum())
    df["txn_date"] = pd.to_datetime(df["txn_date"].str.replace("/", "-", regex=False),
                                    format="%Y-%m-%d")
    df["week_start"] = df["txn_date"] - pd.to_timedelta(df["txn_date"].dt.dayofweek, unit="D")
    record("Parse txn_date", len(df), len(df), slashed,
           "Converted YYYY/MM/DD to YYYY-MM-DD, then to datetime; week_start = Monday")

    # 5. Outliers: IQR fences plus the repeated 250,000 value
    valid = df["amount"].dropna()
    q1, q3 = valid.quantile([0.25, 0.75])
    upper = q3 + 1.5 * (q3 - q1)
    lower = q1 - 1.5 * (q3 - q1)
    df["iqr_outlier"] = (df["amount"] > upper) | (df["amount"] < lower)
    df["suspect_amount"] = df["amount"] == outlier_amount
    record("Flag outliers (IQR)", len(df), len(df), int(df["iqr_outlier"].sum()),
           f"Fences {lower:,.0f} to {upper:,.0f}; flagged in iqr_outlier, rows kept")
    record("Flag suspect 250,000 amounts", len(df), len(df), int(df["suspect_amount"].sum()),
           "Exact repeated round value flagged in suspect_amount, rows kept")

    # 6. Referential integrity: join the register, flag unknown agents
    agents = agents.copy()
    agents["onboarded"] = pd.to_datetime(agents["onboarded"])
    df["agent_id"] = df["agent_id"].str.strip().str.upper()
    df = df.merge(agents, on="agent_id", how="left")
    df["agent_known"] = df["county"].notna()
    df["county"] = df["county"].fillna("Unknown")
    record("Merge with agent register", len(df), len(df), int((~df["agent_known"]).sum()),
           "Left join; unknown agent_id kept, county='Unknown', agent_known=False")

    df = df.sort_values(["txn_date", "txn_id"]).reset_index(drop=True)
    return df, pd.DataFrame(log)


if __name__ == "__main__":
    raw_txns, raw_agents = load_raw()
    clean, log = clean_agent_data(raw_txns, raw_agents)
    print(log.to_string(index=False))
    clean.to_csv("outputs/agent_transactions_clean.csv", index=False)
    print(f"Wrote outputs/agent_transactions_clean.csv ({len(clean)} rows)")
