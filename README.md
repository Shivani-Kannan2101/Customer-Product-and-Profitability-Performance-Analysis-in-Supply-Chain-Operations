# APL Logistics: Customer, Product & Profitability Performance Analysis in Supply Chain Operations
An end-to-end profitability analysis for a global logistics provider, covering 180,519 order records across 40+ fields. This project identifies which customers, products, and markets genuinely drive profit — and where high revenue is masking margin erosion.

**Live Dashboard:** [Add your Streamlit Cloud link here once deployed]

*Raw dataset (180,519 rows, ~60MB) is hosted externally due to GitHub file size limits — see the data source link in `app.py` or one below google drive link.*
Raw Datadet of APL Logistics : https://drive.google.com/file/d/1kgp-0YgmLzTKJNoKnfoAyEMU3e7IiTI5/view?usp=sharing

Excel Analysis:
https://docs.google.com/spreadsheets/d/1LlOw2jDRNEc4AXt31Kl3aS96EesSoX9U/edit?usp=sharing&ouid=102044523404080366069&rtpof=true&sd=true

## Problem Statement
High sales don't always mean high profit. Discounts and shipping costs can silently erode margins, and certain product categories or customers can be loss-making even while generating strong revenue. This project answers:
> Which customers, products, and regions truly generate value for the business — and is pricing/customer strategy revenue-focused but profit-blind?

## Key Findings
| Area | Finding |
|---|---|
| Overall | $36.78M revenue, $3.97M profit, 10.78% overall margin |
| Orders | 18.7% of orders (33,784) are individually loss-making |
| Products | A few specific products (e.g. SOLE ellipticals) are genuine loss-makers despite high sales volume — an example of the "high-revenue, low-margin" pattern the business needed surfaced |
| Categories | Sports/outdoor categories (Fishing, Cleats, Camping & Hiking) are the strongest profit drivers |
| Customers | Top 10 customers (of 20,652) contribute only ~0.5% of total profit — profit is broadly distributed, low concentration risk. However, 4,067 customers (19.7%) are net loss-making overall |
| Discounting | **Clearest driver found** — profit margin declines steadily from 11.75% (0-5% discount) to 9.03% (20-25% discount), confirming discounting as a material margin-erosion factor |
| Delivery / Segment / Market | Margins stay flat (~10-11%) regardless of delivery speed, customer segment, or market — these are not meaningful profit drivers on their own |

## Methodology
1. **Data Cleaning & Validation** — verified zero duplicate rows, reconciled all financial fields (Price × Qty − Discount = Total, 0% mismatch), handled 11 missing values, flagged loss-making orders
2. **Revenue & Profit Overview** — established baseline KPIs; used Delivery Status as a proxy grouping since the dataset has no date/time field
3. **Product & Category Profitability** — identified top/bottom performers by profit and margin
4. **Customer Contribution Analysis** — measured profit concentration and identified loss-making customer relationships
5. **Discount Impact Diagnostics** — banded discount rates (0-5% through 20-25%) and measured margin decay
6. **Market & Regional Analysis** — compared profitability consistency across 5 global markets

Each phase was built and independently verified in **both Excel (pivot tables) and Python (pandas)**, ensuring the analysis is reproducible and cross-checked rather than relying on a single tool.

## Technical Skills Demonstrated
- **Data Cleaning & Validation:** encoding handling (Latin-1), missing value imputation, financial reconciliation logic, duplicate detection at scale (180K+ rows)
- **Exploratory Data Analysis:** Excel PivotTables, Python/Pandas `groupby` aggregation, margin/KPI calculation
- **Data Storytelling:** distinguishing real profit drivers (discount rate) from non-drivers (delivery speed, market, segment) using margin-normalized comparisons rather than raw totals
- **Dashboard Development:** built an interactive Streamlit web app with sidebar filters (Customer Segment, Market), dropdown selectors, bar charts, and a what-if discount simulator
- **Deployment:** version control with Git/GitHub, large-file workarounds (external data hosting), Streamlit Community Cloud deployment
- **Business Communication:** translated technical findings (margin bands, profit concentration ratios) into decision-ready recommendations

## Tech Stack
Python (Pandas) · Excel (PivotTables) · Streamlit Community Cloud

## Repository Structure

├── app.py                          # Streamlit dashboard

├── requirements.txt                # Python dependencies

├── APL_Analysis.ipynb              # Full Python EDA notebook (Phases 1-6)

├── APL_Logistics_Analysis.xlsx     # Excel EDA workbook (PivotTable-equivalent summaries)

└── README.md
```
**Dashboard Features**
- **Revenue & Profit Overview** — company-wide KPIs and delivery-status breakdown
- **Category & Product Profitability** — searchable/filterable profitability table
- **Customer Value Dashboard** — top/bottom customers by profit contribution
- **Discount Impact Analyzer** — margin-by-discount-band chart plus an interactive what-if slider

---
