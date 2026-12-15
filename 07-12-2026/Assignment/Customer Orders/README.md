# Customer Orders ETL Pipeline

Python ETL pipeline that validates, cleans and transforms customer orders from a CSV file and loads them into MySQL.

## Steps
1. Read `customer_orders.csv`
2. Validate data and save failed records to `rejects_records.csv`
3. Clean data and add `Order_Amount` and `Customer_Segment`
4. Load clean data into the MySQL table `customer_orders`
5. Print reconciliation (read, rejected, loaded)

## Run
```
pip install -r requirements.txt
python etl.py
```

Add a `.env` file with `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_NAME` and `DB_PORT`.

docker compose up --build