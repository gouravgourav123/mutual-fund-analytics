import pandas as pd

df = pd.read_csv(
    "data/raw/fund_master.csv",
    sep=";",
    header=None,
    on_bad_lines="skip"
)

df.columns = [
    "Scheme Code",
    "ISIN Div Payout",
    "ISIN Growth",
    "Scheme Name",
    "NAV",
    "Date"
]

df = df.dropna(subset=["Scheme Code"])

print("Total Records:", len(df))
print("\nFirst 5 Records:")
print(df.head())

print("\nUnique Scheme Codes:", df["Scheme Code"].nunique())

print("\nSample Scheme Names:")
print(df["Scheme Name"].head(20))

print("\nUnique Fund Houses:")
fund_houses = df["Scheme Name"].str.split().str[:3].str.join(" ")
print(fund_houses.unique()[:20])
print("\nUnique Categories:")
if "Category" in df.columns:
    print(df["Category"].dropna().unique())
else:
    print("Category column not found")

print("\nUnique Sub Categories:")
if "Sub Category" in df.columns:
    print(df["Sub Category"].dropna().unique())
else:
    print("Sub Category column not found")

print("\nUnique Risk Grades:")
if "Risk Grade" in df.columns:
    print(df["Risk Grade"].dropna().unique())
else:
    print("Risk Grade column not found")

print("\nAMFI Scheme Code Sample:")
print(df["Scheme Code"].head(10))