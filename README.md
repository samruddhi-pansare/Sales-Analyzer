# 📊 Sales Data Analyzer — Python + Pandas

An intermediate-level data analysis project that processes sales CSV data and generates a 4-panel visual dashboard using Pandas, Matplotlib, and Seaborn.

## 🚀 Features

- 📥 Load & clean sales data from CSV
- 💰 Revenue calculations per product, category & region
- 📅 Monthly trend analysis
- 🌍 Regional performance breakdown
- 📊 Auto-generated 4-panel dashboard (saved as PNG)
- 🖨️ Terminal-based text reports with ASCII bar charts

## 🛠️ Tech Stack

- Python 3.8+
- Pandas
- Matplotlib
- Seaborn

## 📦 Setup

```bash
git clone https://github.com/YOUR_USERNAME/sales-analyzer.git
cd sales-analyzer
pip install pandas matplotlib seaborn
python analyzer.py
```

## 📊 Output Dashboard

The script generates `sales_dashboard.png` with:

| Chart | Description |
|-------|-------------|
| Monthly Revenue | Bar chart of revenue over time |
| Category Pie | Share by product category |
| Product Comparison | Horizontal bar chart |
| Region × Category | Heatmap of revenue distribution |

## 📁 Project Structure

```
sales-analyzer/
├── analyzer.py       # Main analysis script (includes sample data)
├── sales.csv         # (Optional) Your own CSV file
└── README.md
```

## 📝 CSV Format

```
date,product,category,units_sold,unit_price,region
2025-01-05,Widget A,Electronics,120,499,North
```

## 🔮 Extend It

- Read real CSV from command-line: `python analyzer.py --file data.csv`
- Export report to PDF with `fpdf`
- Add time-series forecasting with `statsmodels`
- Build a Streamlit dashboard

## 📄 License

MIT
