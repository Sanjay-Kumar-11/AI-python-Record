import pandas as pd
import matplotlib.pyplot as plt

# 1. Load & Prepare Data
df = pd.read_csv("experiment_9_retail_sales.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

# 2. Print Summary & Groupings
print(f"Total Units: {df['Units_Sold'].sum()} | Total Revenue: Rs. {df['Revenue'].sum()}\n")

monthly = df.groupby(df["Date"].dt.to_period("M").astype(str))["Revenue"].sum()
category = df.groupby("Category")["Revenue"].sum()
region = df.groupby("Region")["Revenue"].sum()

for title, data in [("MONTHLY", monthly), ("CATEGORY", category), ("REGION", region)]:
    print(f"--- {title} REVENUE ---\n{data}\n")

# 3. Plot All 4 Charts in One Window
fig, ax = plt.subplots(2, 2, figsize=(12, 8))

monthly.plot(ax=ax[0, 0], marker="o", title="Monthly Retail Revenue", ylabel="Revenue (Rs.)", grid=True)
category.plot(kind="bar", ax=ax[0, 1], color="lightgreen", edgecolor="black", rot=0, title="Category-wise Revenue")
region.plot(kind="pie", ax=ax[1, 0], autopct="%1.1f%%", startangle=90, ylabel="", title="Region-wise Revenue")
ax[1, 1].scatter(df["Units_Sold"], df["Revenue"], color="red")
ax[1, 1].set(title="Units Sold vs Revenue", xlabel="Units Sold", ylabel="Revenue (Rs.)")
ax[1, 1].grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show() 
 