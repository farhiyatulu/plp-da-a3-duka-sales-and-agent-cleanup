# PLP DA Assignment 3: Duka Sales Exploration and Agent Data Cleanup

Two client engagements in one repository, using Python (pandas) and Excel.

## Engagements
1. **Duka Electronics:** half-year (January to June 2026) sales exploration for the Head of Sales.
2. **Mobile money agent network:** audit, clean and summarise an unreliable transaction extract, merged with the agent register.

## How to run
```bash
pip install -r requirements.txt
mkdir -p outputs excel
python3 generate_data.py
jupyter nbconvert --to notebook --execute --inplace duka_sales_exploration.ipynb
jupyter nbconvert --to notebook --execute --inplace agent_cleanup.ipynb
```
`generate_data.py` creates `duka_sales.csv`, `agents.csv` and `agent_transactions.csv`. These raw CSVs are generated locally and are not committed (see `.gitignore`).

## Files