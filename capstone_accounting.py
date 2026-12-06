# """
# ISM2411 Capstone — Accounting Analysis
# Author: Leonard Welch
# Date:  December 6, 2026

# Business Questions:
#   1. Which expense category accounts for the most company net spending?
#   2. Which vendors receive the most company net spending?
#   3. Does spending jump at the start or the end of the year?

# AI Disclosure: 
# ChatGPT: Mainly used for matplotlib syntax,how to display the numbers and putting an M (standing for millions)
# next to it in order to make it visually appealing (Used specifically in lines 88, 115, 138). Had it help me explain 
# what plt.gca() does as well as plt.FuncFormatter(). Asked how to organize project files as well as the process
# of recording with zoom. Got help with correctly linking youtube video to README.
# Github Copilot: Offered some in text suggestions mainly for 
# pandas operations.


import pandas as pd
import matplotlib.pyplot as plt


# # ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_accounting.csv"   
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())

# # ── 2. CLEAN ──────────────────────────────────────────────────

# Standardize the column names to make them easier to reference in Python.
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Convert invoice dates to datetime format.
# Invalid or missing dates become NaT so they can be excluded.
df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")
df = df.dropna(subset=["invoice_date"])

# Remove dollar signs and commas so invoice amounts can be used numerically.
df["amount"] = df["amount"].str.replace("$", "", regex=False)
df["amount"] = df["amount"].str.replace(",", "", regex=False)
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Standardize expense category names by correcting the capitalization,
# spacing, and common spelling mistakes.
df["expense_category"] = df["expense_category"].str.strip().str.title()

df["expense_category"] = df["expense_category"].replace({
    "Sofware": "Software",
    "Office Suplies": "Office Supplies"
})

print("Clean shape:", df.shape)

# # ── 3. DERIVED COLUMNS ────────────────────────────────────────
# Create month and quarter columns from invoice dates
# Reason: These columns allow the invoices to be grouped by month and quarter.

df["month"] = df["invoice_date"].dt.month
df["quarter"] = df["invoice_date"].dt.quarter
# # ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────
# Display descriptive statistics for the cleaned accounting data
print("\nDescriptive stats (clean):")
print(df.describe())

# Summarize invoice amounts by expense category
print("\nAmount by expense category:")
print(df.groupby("expense_category")["amount"].sum().sort_values(ascending=False))

# # ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Which expense category accounts for the most company net spending?

# Analysis Code
spending_by_category = (df.groupby("expense_category")["amount"].sum().sort_values(ascending=False)
)
print ("\nTotal spending by expense category:")
print(spending_by_category)

# A bar chart of net spending by expense category 
plt.figure(figsize=(10, 6))
spending_by_category.plot(kind="bar", color="skyblue")
plt.title("Net company spending by Expense Category")
plt.xlabel("Expense Category")
plt.ylabel("Net Spending ($)" )

# Going to display spending in millions, makes the y-axis easier to read
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x*1e-6:,.1f}M'))

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/spending_by_category.png", dpi = 150)


# # [The chart shows that the Software expense category accounts for the largest share of the company's total net spending.]

# # ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# [Which vendors receive the most company net spending?]

# [Calculating the net spending by vendor and sorting it in descending order]
spending_by_vendor = (
    df.groupby("vendor")["amount"].sum().sort_values(ascending=False)
)

print("\nQuestion 2: Net Spending by Vendor")
print(spending_by_vendor)

# Creating a bar chart to visualize and compare the net spending by vendor]
plt.figure(figsize=(10, 6))
spending_by_vendor.plot(kind="bar", color="lightgreen")
plt.title("Net Company Spending By Vendor")
plt.xlabel("Vendor")
plt.ylabel("Net Spending ($)")

plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x*1e-6:,.1f}M'))

plt.xticks(rotation=45, ha="right") 
plt.tight_layout()
plt.savefig("charts/spending_by_vendor.png", dpi=150)



#  ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# [Does spending jump at the start or the end of the year?]

# [Calculating the net spending by month ]
spending_by_month = (df.groupby("month")["amount"].sum())

print("\nQuestion 3: Net Spending by Month")
print(spending_by_month)

# Creating a line chart that shows net spending by month 
plt.figure(figsize=(10, 6))
spending_by_month.plot(kind="line", marker="o", color="orange")
plt.title("Net Company Spending By Month")
plt.xlabel("Month")
plt.ylabel("Net Spending ($)")
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x*1e-6:,.1f}M'))
plt.xticks(range(1, 13))  # Shows all months on the x-axis
plt.tight_layout()
plt.savefig("charts/spending_by_month.png", dpi=150)



# # ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")

plt.show()