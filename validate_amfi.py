import pandas as pd

# Read Fund Master
fund_master = pd.read_csv(
    "data/raw/fund_master.csv",
    sep=";",
    engine="python",
    on_bad_lines="skip"
)

# Read Live NAV
nav_history = pd.read_csv("data/raw/live_nav.csv")

# Get Scheme Codes
fund_codes = set(fund_master["Scheme Code"].dropna().astype(str))
nav_codes = set(nav_history["Code"].dropna().astype(str))

# Compare
missing = fund_codes - nav_codes

print("Total Fund Master Codes:", len(fund_codes))
print("Total NAV Codes:", len(nav_codes))
print("Missing Codes:", len(missing))

if len(missing) == 0:
    print("\n✅ All AMFI scheme codes are present.")
else:
    print("\n❌ Missing AMFI Codes (First 20):")
    print(list(missing)[:20])