# Using context managers for transactions and resources

import sqlite3
from contextlib import contextmanager

@contextmanager
def db_tran(conn):
  try:
    yield conn
    conn.commit()
    print("Transaction Commited")
  except:
    conn.rollback()
    print("Transaction Rolled Back")
    raise

con = sqlite3.connect("companasdfdy.db")

try:
 with db_tran(con) as db:
  db.execute("""
    CREATE TABLE IF NOT EXISTS employees(
      id INTEGER PRIMARY KEY,
      name TEXT
    )
  """)
  db.execute(
    "INSERT INTO employees (name) VALUES (?)",
    ("Alice",)
  )
finally:
  con.close()