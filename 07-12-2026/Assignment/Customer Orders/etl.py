import pandas as pd
import os
from db import load_data
from logger import get_logger

logger = get_logger(__name__)

os.makedirs("output", exist_ok=True)

# load the csv file
df = pd.read_csv("customer_orders.csv")

print("==================================")
print(f"total records: {len(df)}")
print("==================================")
logger.info("Total records: %d", len(df))


# Convert Unit_Price, Quantity to numeric and Order_Date to datetime
df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

print("==================================")
print("converted Unit_Price, Quantity to numeric and Order_Date to datetime")
print(df[["Unit_Price", "Quantity", "Order_Date"]])
print("==================================")
logger.debug("Converted Unit_Price, Quantity, Order_Date:\n%s", df[["Unit_Price", "Quantity", "Order_Date"]])


# Regex pattern for email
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

# print + log rejects per rule BEFORE removing
for reason, mask in rules.items():
  print("==================================")
  print(f"{reason}:\n", df[mask])
  logger.warning("%s: %d", reason, int(mask.sum()))
  logger.debug("%s:\n%s", reason, df[mask])
print("==================================")


# build Reject_Reason (a row can fail more than one rule)
reasons = pd.Series("", index=df.index)
for reason, mask in rules.items():
  reasons[mask] = reasons[mask] + reason + "; "

# Rejected Records
reject = df[reasons != ""].copy()
reject["Reject_Reason"] = reasons[reasons != ""].str[:-2]

print("==================================")
print(f"Rejected Records size: {len(reject)}")
print(f"Rejected Records: \n\n{reject.reset_index(drop=True)}")
print("==================================")
logger.warning("Rejected records: %d", len(reject))
logger.debug("Rejected records:\n%s", reject.reset_index(drop=True))


# Clean df
clean_df = df.drop(reject.index).reset_index(drop=True).copy()

print("==================================")
print(f"Clean Records size: {len(clean_df)}")
print(f"Clean Records: \n\n{clean_df}")
print("==================================")
logger.info("Clean records: %d", len(clean_df))
logger.debug("Clean records:\n%s", clean_df)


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

new_cols = clean_df[["Customer_Segment", "Order_Amount"]]
print("==================================")
print(f"After Transformation/adding 2 new columns: \n\n{new_cols}")
print("==================================")
logger.info("Transformation done: added Order_Amount and Customer_Segment")
logger.debug("After transformation:\n%s", new_cols)

print("==================================")
print(f"Total Records: {len(df)} \nRejected Records: {len(reject)} \nClean Records {len(clean_df)}")
print("==================================")


# rejected records csv
reject.to_csv("output/rejects_records.csv", index=False)


# load to sql (returns the real row count from MySQL)
print("==================================")
print("Loading into MySQL")
logger.info("Loading into MySQL")
try:
  loaded = load_data(clean_df)
except Exception:
  logger.exception("Load failed")
  raise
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

logger.info("Records in original file : %d", len(df))
logger.info("Records rejected         : %d", len(reject))
logger.info("Records loaded in table  : %d", loaded)
logger.info("Read = Rejected + Loaded : %s", len(df) == len(reject) + loaded)