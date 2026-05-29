import duckdb
import os

db_path = "/home/gli/dev/test/airflow/sync_voucher_test/duckdb/warehouse.duckdb"

# Remove if exists
if os.path.exists(db_path):
    os.remove(db_path)

# Create new database
conn = duckdb.connect(db_path)