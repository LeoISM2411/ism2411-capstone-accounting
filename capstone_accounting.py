# """
# ISM2411 Capstone — Accounting Analysis
# Author: Leonard Welch
# Date:   [Submission Date]

# Business Questions:
#   1. [Your question 1]
#   2. [Your question 2]
#   3. [Your question 3]

# AI Disclosure: [What, if anything, you used AI for]
# """

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# # ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_accounting.csv"   # ← your dataset's file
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

# Standardize expense category names by correctin the capitalization,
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
# # [State your question in a comment]
# # [Your analysis code here]
# # [Your chart code here — with title, axis labels, savefig, show]
# # [Write a one-sentence finding in a comment]

# # ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# # [State your question]
# # [Analysis + chart]

# # ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# # [State your question]
# # [Analysis + chart]

# # ── 8. SAVE CLEAN DATA ────────────────────────────────────────
# df.to_csv("data/clean_data.csv", index=False)
# print("\nCapstone complete. Clean data saved to data/clean_data.csv")