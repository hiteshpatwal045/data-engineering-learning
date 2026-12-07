# importing the libraries
import pandas as pd
from db import load_data

# load the csv file
df = pd.read_csv("customer_orders.csv")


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

# All validation
duplicate_ids = df[df["Order_ID"].duplicated()]
long_names    = df[df["Customer_Name"].str.len() > 30]
missing_state = df[df["State"].isna()]
bad_price     = df[(df["Unit_Price"].isna()) | (df["Unit_Price"] <= 0)]
bad_date      = df[df["Order_Date"].isna()]
null_category = df[(df["Product_Category"] == "-") | (df["Product_Category"].isna())]
neg_quantity  = df[(df["Quantity"].isna()) | (df["Quantity"] < 0)]
invalid_email = df[~df["Email"].str.match(pattern,na=False)]


# print rejects BEFORE removing, and save them
print("==================================")
print("Duplicate Order IDs:\n", duplicate_ids)
print("==================================")
print("Invalid emails:\n", invalid_email)
print("==================================")
print("Invalid dates:\n", bad_date)
print("==================================")
print("Null category:\n", null_category)
print("==================================")
print("Negative quantity:\n", neg_quantity)
print("==================================")
print("Invalid price:\n", bad_price)
print("==================================")
print("Missing state:\n", missing_state)
print("==================================")
print("Name > 30:\n", long_names)
print("==================================")


# Rejected Records
print("==================================")
reject  = pd.concat([
  duplicate_ids,
  invalid_email,
  bad_date,
  null_category,
  neg_quantity,
  bad_price,
  missing_state,
  long_names
]).drop_duplicates()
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
reject.to_csv("rejects_records.csv", index=False)


# load to sql
print("==================================")
print("Loading into MySQL")
load_data(clean_df)
print("==================================")



# reconciliation
print("==================================")
print("Reconciliation")
print(f"Records in original file : {len(df)}")
print(f"Records loaded in table  : {len(clean_df)}")
print(f"Difference               : {len(df) - len(clean_df)}")
print("Difference:")
print(f"Duplicate Order ID    : {len(duplicate_ids)}")
print(f"Invalid email         : {len(invalid_email)}")
print(f"Invalid date          : {len(bad_date)}")
print(f"Null product category : {len(null_category)}")
print(f"Negative quantity     : {len(neg_quantity)}")
print(f"Invalid unit price    : {len(bad_price)}")
print(f"Missing state         : {len(missing_state)}")
print(f"Name length > 30      : {len(long_names)}")
print("==================================")