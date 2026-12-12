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
## Executive summary
- **Nairobi** is Duka's strongest branch with KES 26,106,100 (36.4% of the KES 71,792,500 half-year revenue) from 376 orders, and branch rankings by revenue and by orders are identical because order values are similar everywhere.
- **Laptops** generate 57.9% of revenue (KES 41,535,000) while Tablets sell the most units (691), so protecting laptop stock and pricing matters more than chasing unit volume.
- **Weekend and weekday** customers spend the same per order (KES 71,972 against KES 71,724), but weekends see about 4% fewer orders per day (138.5 against 144.6).
- **Revenue peaked in April** at KES 13,518,300 and fell to KES 10,903,400 in June, which is 19.3% lower than the peak, so the May to June slide deserves attention.
- **Premium online orders** from Nairobi and Mombasa number 83 and bring in KES 10,218,000 (14.2% of revenue).

## Row counts before and after

## Executive summary
- **Nairobi** is Duka's strongest branch with KES 26,106,100 (36.4% of the KES 71,792,500 half-year revenue) from 376 orders, and branch rankings by revenue and by orders are identical because order values are similar everywhere.
- **Laptops** generate 57.9% of revenue (KES 41,535,000) while Tablets sell the most units (691), so protecting laptop stock and pricing matters more than chasing unit volume.
- **Weekend and weekday** customers spend the same per order (KES 71,972 against KES 71,724), but weekends see about 4% fewer orders per day (138.5 against 144.6).
- **Revenue peaked in April** at KES 13,518,300 and fell to KES 10,903,400 in June, which is 19.3% lower than the peak, so the May to June slide deserves attention.
- **Premium online orders** from Nairobi and Mombasa number 83 and bring in KES 10,218,000 (14.2% of revenue).

## Row counts before and after EOF

Add one more bullet to the agent findings. It says what the pipeline did with the other issues, so check it against your notebook's log:
```bash
cat >> README.md << 'EOF'

The 600 cleaned rows keep the flagged problems rather than dropping them. Missing or "N/A" amounts, IQR outliers and the repeated KES 250,000 values are flagged, and unknown agents such as AG099 are kept with a flag after the left join. See the cleaning log in `agent_cleanup.ipynb`.

## Executive summary
- **Nairobi** is Duka's strongest branch with KES 26,106,100 (36.4% of the KES 71,792,500 half-year revenue) from 376 orders, and branch rankings by revenue and by orders are identical because order values are similar everywhere.
- **Laptops** generate 57.9% of revenue (KES 41,535,000) while Tablets sell the most units (691), so protecting laptop stock and pricing matters more than chasing unit volume.
- **Weekend and weekday** customers spend the same per order (KES 71,972 against KES 71,724), but weekends see about 4% fewer orders per day (138.5 against 144.6).
- **Revenue peaked in April** at KES 13,518,300 and fell to KES 10,903,400 in June, which is 19.3% lower than the peak, so the May to June slide deserves attention.
- **Premium online orders** from Nairobi and Mombasa number 83 and bring in KES 10,218,000 (14.2% of revenue).

## Row counts before and after
- **Duka sales (duka_sales.csv):** 1,000 rows before, 1,000 after. No cleaning was needed (0 missing values, 0 duplicates).
- **Agent transactions:** 612 rows before, 600 after. 12 duplicate txn_id rows were removed.

The 600 cleaned rows keep the flagged problems rather than dropping them. Missing or "N/A" amounts, IQR outliers and the repeated KES 250,000 values are flagged, and unknown agents such as AG099 are kept with a flag after the left join. See the cleaning log in agent_cleanup.ipynb.
