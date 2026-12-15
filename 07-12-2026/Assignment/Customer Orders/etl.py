# importing the libraries
import pandas as pd
import os
from db import load_data

# load the csv file
df = pd.read_csv("customer_orders.csv")

os.makedirs("output", exist_ok=True)


# total records in the csv file
print("==================================")
print(f"total records: ")
print(len(df))
print("==================================")


# Convert price and quantity to numeric
print("==================================")
print("converting the Unit_Price into numeric ")
df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")
print(df["Unit_Price"])
print("==================================")


# converting the Quantity into numeric
print("==================================")
print("converting the Quantity into numeric")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
print(df["Quantity"])
print("==================================")


# converting order_date into datetime
print("==================================")
print("converting order_date into datetime")
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
print(df["Order_Date"])
print("==================================")


# Regex pattern for matching pattern
pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

# All validation rules (reason -> which rows fail it)
rules = {
  "Duplicate Order ID":    df["Order_ID"].duplicated(),
  "Null Order ID":         df["Order_ID"].isna(),
  "Null Customer ID":      df["Customer_ID"].isna(),
  "Null Customer Name":    df["Customer_Name"].isna(),
  "Name > 30":             df["Customer_Name"].str.len() > 30,
  "Invalid email":         ~df["Email"].str.match(pattern, na=False),
  "Invalid date":          df["Order_Date"].isna(),
  "Null product category": (df["Product_Category"] == "-") | (df["Product_Category"].isna()),
  "Negative quantity":     (df["Quantity"].isna()) | (df["Quantity"] < 0),
  "Invalid unit price":    (df["Unit_Price"].isna()) | (df["Unit_Price"] <= 0),
  "Missing state":         df["State"].isna(),
}

# print rejects per rule BEFORE removing
for reason, mask in rules.items():
  print("==================================")
  print(f"{reason}:\n", df[mask])
print("==================================")


# build Reject_Reason (a row can fail more than one rule)
reasons = pd.Series("", index=df.index)
for reason, mask in rules.items():
  reasons[mask] = reasons[mask] + reason + "; "

# Rejected Records
print("==================================")
reject = df[reasons != ""].copy()
reject["Reject_Reason"] = reasons[reasons != ""].str[:-2]
print(f"Rejected Records size: \n{len(reject)}")
print("==================================")
print(f"Rejected Records: \n\n{reject.reset_index(drop=True)}")
print("==================================")


# Clean df
print("==================================")
clean_df = df.drop(reject.index).reset_index(drop=True).copy()
print(f"Clean Records size: \n{len(clean_df)}")
print("==================================")
print(f"Clean Records: \n\n{clean_df}")
print("==================================")


def transform(a):
  if a >= 50000:
    return "Premium"
  elif a >= 20000:
    return "Gold"
  elif a >= 5000:
    return "Silver"
  else:
    return "Standard"

# transform
clean_df["Order_Amount"] = clean_df["Quantity"] * clean_df["Unit_Price"]
clean_df["Customer_Segment"] = clean_df["Order_Amount"].apply(transform)

print("==================================")
print(f"After Transformation/adding 2 new columns: \n\n{clean_df[["Customer_Segment","Order_Amount"]]}")
print("==================================")

print("==================================")
print(f"Total Records: {len(df)} \nRejected Records: {len(reject)} \nClean Records {len(clean_df)}")
print("==================================")


# rejected records csv
reject.to_csv("output/rejects_records.csv", index=False)


# load to sql (returns the real row count from MySQL)
print("==================================")
print("Loading into MySQL")
loaded = load_data(clean_df)
print("==================================")


# reconciliation
print("==================================")
print("Reconciliation")
print(f"Records in original file : {len(df)}")
print(f"Records rejected         : {len(reject)}")
print(f"Records loaded in table  : {loaded}")
print(f"Read = Rejected + Loaded : {len(df) == len(reject) + loaded}")
print("Rejected by rule (a row can fail more than one rule):")
for reason, mask in rules.items():
  print(f"{reason:<22}: {int(mask.sum())}")
print("==================================")