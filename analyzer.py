"""
Sales Data Analyzer
────────────────────
Intermediate Python + Pandas data analysis project.
Analyzes a CSV of sales records and generates insights + charts.

Requirements: pip install pandas matplotlib seaborn
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os
from io import StringIO

# ── Sample Data (Replace with: df = pd.read_csv('sales.csv')) ─────────────────
SAMPLE_CSV = """date,product,category,units_sold,unit_price,region
2025-01-05,Widget A,Electronics,120,499,North
2025-01-10,Gadget B,Electronics,85,1299,South
2025-01-15,Book C,Books,200,299,East
2025-02-03,Widget A,Electronics,140,499,East
2025-02-08,Gadget B,Electronics,60,1299,North
2025-02-20,Shirt D,Clothing,300,799,West
2025-03-01,Book C,Books,180,299,South
2025-03-12,Widget A,Electronics,100,499,West
2025-03-25,Shirt D,Clothing,250,799,North
2025-04-02,Gadget B,Electronics,110,1299,East
2025-04-18,Book C,Books,220,299,West
2025-04-22,Shirt D,Clothing,310,799,South
2025-05-05,Widget A,Electronics,160,499,South
2025-05-14,Gadget B,Electronics,95,1299,West
2025-05-30,Book C,Books,190,299,North
"""

# ── Load & Prepare ─────────────────────────────────────────────────────────────
df = pd.read_csv(StringIO(SAMPLE_CSV))
df["date"] = pd.to_datetime(df["date"])
df["revenue"] = df["units_sold"] * df["unit_price"]
df["month"] = df["date"].dt.to_period("M")

print("=" * 55)
print("  SALES DATA ANALYZER")
print("=" * 55)
print(f"\n📦 Dataset: {len(df)} records | {df['date'].min().date()} → {df['date'].max().date()}")
print(f"💰 Total Revenue: ₹{df['revenue'].sum():,.0f}")
print(f"📊 Products: {df['product'].nunique()} | Regions: {df['region'].nunique()}")

# ── Analysis 1: Revenue by Category ───────────────────────────────────────────
print("\n📂 Revenue by Category:")
cat_rev = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
for cat, rev in cat_rev.items():
    bar = "█" * int(rev / 20000)
    print(f"  {cat:<15} ₹{rev:>10,.0f}  {bar}")

# ── Analysis 2: Top Products ───────────────────────────────────────────────────
print("\n🏆 Top Products by Revenue:")
top_products = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
for i, (prod, rev) in enumerate(top_products.items(), 1):
    print(f"  {i}. {prod:<15} ₹{rev:,.0f}")

# ── Analysis 3: Monthly Trend ──────────────────────────────────────────────────
print("\n📅 Monthly Revenue Trend:")
monthly = df.groupby("month")["revenue"].sum()
for month, rev in monthly.items():
    bar = "▓" * int(rev / 10000)
    print(f"  {str(month):<10} {bar} ₹{rev:,.0f}")

# ── Analysis 4: Region Performance ────────────────────────────────────────────
print("\n🌍 Revenue by Region:")
region_rev = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
for region, rev in region_rev.items():
    share = rev / df["revenue"].sum() * 100
    print(f"  {region:<10} ₹{rev:>10,.0f}  ({share:.1f}%)")

# ── Visualization ──────────────────────────────────────────────────────────────
sns.set_theme(style="darkgrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Sales Dashboard", fontsize=18, fontweight="bold", y=1.01)

# Chart 1: Monthly Revenue
monthly.index = monthly.index.astype(str)
axes[0, 0].bar(monthly.index, monthly.values, color=sns.color_palette("viridis", len(monthly)))
axes[0, 0].set_title("Monthly Revenue")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Revenue (₹)")
axes[0, 0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))

# Chart 2: Category Pie
axes[0, 1].pie(cat_rev.values, labels=cat_rev.index, autopct="%1.1f%%",
               colors=sns.color_palette("Set2"))
axes[0, 1].set_title("Revenue by Category")

# Chart 3: Top Products Bar
colors = sns.color_palette("rocket", len(top_products))
axes[1, 0].barh(top_products.index[::-1], top_products.values[::-1], color=colors)
axes[1, 0].set_title("Product Revenue Comparison")
axes[1, 0].set_xlabel("Revenue (₹)")

# Chart 4: Region Heatmap
pivot = df.pivot_table(values="revenue", index="region", columns="category", aggfunc="sum", fill_value=0)
sns.heatmap(pivot, ax=axes[1, 1], cmap="YlOrRd", fmt=".0f", annot=True, cbar_kws={"label": "Revenue (₹)"})
axes[1, 1].set_title("Region × Category Heatmap")

plt.tight_layout()
out_path = "sales_dashboard.png"
plt.savefig(out_path, dpi=150, bbox_inches="tight")
print(f"\n✅ Dashboard saved → {out_path}")
plt.show()
