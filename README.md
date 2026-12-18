# Sales Performance Dashboard Task (FY 2025)

A complete data visualization and version control project built for **Project 1** coursework, combining a clean retail sales dataset (`sales_dataset.csv`), an automated Python analysis script (`sales_analysis.py`), and generated business intelligence charts ready for GitHub, Power BI, or Tableau.

---

## Project Structure

```text
Sales-Dashboard-Task/
├── sales_dataset.csv          # Clean 360-order FY 2025 retail sales dataset
├── sales_analysis.py          # Python script that computes KPIs & generates charts
├── requirements.txt           # Python package dependencies
├── .gitignore                 # Excludes cache, virtual envs, secrets & IDE files
├── README.md                  # Project documentation
└── charts/
    ├── monthly_revenue_trend.png
    ├── revenue_by_category.png
    ├── revenue_by_region.png
    └── channel_segment_mix.png
```

---

## Key Performance Indicators (FY 2025)

| Metric | Value |
| --- | --- |
| Total Orders | 360 |
| Total Units Sold | 1,335 |
| Total Net Revenue | $104,631.70 |
| Total Profit | $42,453.70 |
| Overall Profit Margin | 40.57% |
| Average Order Value | $290.64 |

### Top Insights
* **Top Category by Revenue:** Home & Kitchen ($37,583.35) followed by Office Supplies ($33,635.40). Electronics leads unit volume (483 units).
* **Peak Month:** May 2025 ($13,826.75 net revenue, $5,521.75 profit), followed closely by December 2025 ($12,334.60).
* **Leading Region:** Greater Cairo generates 41.5% of total revenue ($43,389.40 across 133 orders).
* **Primary Channel:** Online Store contributes 45.5% of revenue ($47,624.85).
* **Top Product:** Ergonomic Chair ($26,000.00 net revenue, 106 units sold).

---

## Visual Preview

### Monthly Revenue & Profit Trend
![Monthly Revenue Trend](charts/monthly_revenue_trend.png)

### Revenue vs. Profit by Category
![Revenue by Category](charts/revenue_by_category.png)

### Regional Revenue Share
![Revenue by Region](charts/revenue_by_region.png)

### Sales Channel & Customer Segment Mix
![Channel and Segment Mix](charts/channel_segment_mix.png)

---

## Installation & Running Locally

1. Clone this repository:
   ```bash
   git clone <your-repository-url>
   cd Sales-Dashboard-Task
   ```
2. Install required Python libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the analysis script to print KPIs and regenerate all charts:
   ```bash
   python sales_analysis.py
   ```

---

## Using the Dataset in Power BI or Tableau

1. Open **Power BI Desktop** (or **Tableau Public**).
2. Import `sales_dataset.csv` via **Get Data -> Text/CSV**.
3. Build recommended visuals:
   * **KPI Cards:** Total `Net_Revenue`, Total `Profit`, `COUNT(Order_ID)`, Profit Margin (`SUM(Profit) / SUM(Net_Revenue)`).
   * **Line Chart:** `Month` on X-axis vs. `Net_Revenue` and `Profit`.
   * **Clustered Bar Chart:** `Category` vs. `Net_Revenue` and `Profit`.
   * **Filled / Bubble Map:** `City` sized by `Net_Revenue`.
   * **Donut Chart:** `Sales_Channel` share of `Net_Revenue`.
   * **Slicers / Filters:** `Quarter`, `Region`, `Customer_Segment`.

---

## Git & GitHub Workflow Used

```bash
git init
git add .
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git commit -m "feat: add FY 2025 sales analysis dashboard and dataset"
git remote add origin https://github.com/<username>/<repo-name>.git
git branch -M main
git push -u origin main
```

---

## Note on Data
`sales_dataset.csv` is a synthetic educational dataset created for coursework demonstration and dashboard practice.
