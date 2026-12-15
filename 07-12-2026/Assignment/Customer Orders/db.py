import os
import mysql.connector
from dotenv import load_dotenv
from logger import get_logger

load_dotenv()
logger = get_logger(__name__)

USER = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASSWORD")
HOST = os.getenv("DB_HOST")
PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME")


def get_connection():
  logger.info("Connecting to MySQL at %s:%s", HOST, PORT)
  conn = mysql.connector.connect(host=HOST, user=USER, password=PASSWORD, port=PORT)
  cursor = conn.cursor()
  cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
  cursor.close()
  conn.database = DB_NAME
  return conn


def create_table(cursor):
  cursor.execute("""
  CREATE TABLE IF NOT EXISTS customer_orders (
    order_id VARCHAR(15) PRIMARY KEY,
    customer_id VARCHAR(15) NOT NULL,
    customer_name VARCHAR(30) NOT NULL,
    email VARCHAR(100) NOT NULL,
    order_date DATE NOT NULL,
    product_category VARCHAR(30) NOT NULL,
    quantity INT,
    unit_price DECIMAL(10,2),
    order_amount DECIMAL(12,2),
    customer_segment VARCHAR(20),
    state VARCHAR(30)
  )
  """)


def build_rows(df):
  rows = []
  for _, row in df.iterrows():
    rows.append((
      row["Order_ID"],
      row["Customer_ID"],
      row["Customer_Name"],
      row["Email"],
      row["Order_Date"].date(),
      row["Product_Category"],
      int(row["Quantity"]),
      float(row["Unit_Price"]),
      float(row["Order_Amount"]),
      row["Customer_Segment"],
      row["State"],
    ))
  return rows


def load_data(df):
  conn = get_connection()
  cursor = conn.cursor()

  try:
    create_table(cursor)

    cursor.execute("DELETE FROM customer_orders")
    logger.info("Old rows cleared from customer_orders")

    query = """
    INSERT INTO customer_orders
    (order_id, customer_id, customer_name, email, order_date, product_category,
    quantity, unit_price, order_amount, customer_segment, state)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(query, build_rows(df))
    conn.commit()

    cursor.execute("SELECT COUNT(*) FROM customer_orders")
    count = cursor.fetchone()[0]
    logger.info("Records loaded: %d", count)
    return count

  except mysql.connector.Error as e:
    conn.rollback()
    logger.error("Load failed, rolled back: %s", e)
    raise

  finally:
    cursor.close()
    conn.close()