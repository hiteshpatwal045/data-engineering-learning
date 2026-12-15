# Customer Orders ETL Pipeline

Python ETL pipeline that reads daily customer orders from a CSV, validates and cleans them, adds derived columns, and loads the result into MySQL.

## Pipeline

1. **Extract**: read `customer_orders.csv`
2. **Validate**: check each row against 11 rules (duplicate ID, null ID/name, name > 30 chars, invalid email, invalid date, null category, negative quantity, invalid price, missing state). A row failing several rules gets all reasons.
3. **Reject**: save failed rows with a `Reject_Reason` to `output/rejects_records.csv`
4. **Transform**: add `Order_Amount` (quantity × unit price) and `Customer_Segment`

   | Order amount | Segment |
   | --- | --- |
   | >= 50000 | Premium |
   | >= 20000 | Gold |
   | >= 5000 | Silver |
   | below 5000 | Standard |

5. **Load**: write clean rows to the MySQL table `customer_orders` (old rows are replaced on each run)
6. **Reconcile**: check that `read = rejected + loaded`

## Project structure

```
etl.py            main pipeline
rules.py          validation rules, type conversion, segment logic
db.py             MySQL connection, table creation, load
logger.py         logging setup (console + file)
tests/            pytest tests
Dockerfile, docker-compose.yml
```

## Setup

Create a `.env` file (it is git-ignored):

```
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=localhost
DB_NAME=orders_db
DB_PORT=3306
```

## Run

**Locally** (needs a running MySQL):

```
pip install -r requirements.txt
python etl.py
```

**With Docker** (starts MySQL and the pipeline together):

```
docker compose up --build
```

## Output

- `output/rejects_records.csv`: rejected rows with reasons
- `logs/app.log`: full log (also printed to the console)
- MySQL table `customer_orders`: clean, transformed rows

## Tests

```
pip install pytest
pytest
```

The tests cover each validation rule, type conversion and the segment boundaries. They need no database.
