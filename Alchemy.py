import pandas as pd
from sqlalchemy import create_engine, text, Boolean, Column, Float, Integer, MetaData, String, insert, Table


# engine = create_engine("sqlite:///demo.db")
# df = pd.DataFrame({
#     "Item": ['Rice', 'Oil', 'Tea'],
#     "Qty": [5, 2, 9],
#     "Price": [250, 150, 200]
# })

# df.to_sql("sales", engine, index=False, if_exists="replace")

# query = """
# SELECT Item, Qty * Price as revenue from sales
# where Qty > :ming
# ORDER BY revenue DESC
# """

# out = pd.read_sql(text(query), engine, params={"ming": 1})
# print(out)

print("*************************************************************************************************")

print("4 FUNDAMENTALS OF SQLALCHEMY (1. THE ENGINE, 2. METADATA, 3. CONNECTION, 4. QUERY EXPRESSION)")

# 1. Create the Engine
# Using an in-memory SQLite database so you can run this immediately with zero setup.


# 1. CREATE THE ENGINE
engine = create_engine("sqlite:///:memory:")

# 2. DEFINE THE TABLE (Updated to match your 'sales' data and query)
metadata = MetaData()

sales_table = Table(
    "sales",
    metadata,
    Column("sale_id", Integer, primary_key=True),
    Column("Item", String),
    Column("Qty", Integer),
    Column("Price", Float),
)

# Create the actual table inside the database
metadata.create_all(engine)

# 3. INSERT IMAGINARY DATA
sample_data = [
    {"sale_id": 1, "Item": "Laptop", "Qty": 3,    "Price": 1000.0},
    {"sale_id": 2, "Item": "Mouse", "Qty": 15,    "Price": 25.0},
    {"sale_id": 3, "Item": "Keyboard", "Qty": 8,  "Price": 75.0},
    {"sale_id": 4, "Item": "Monitor", "Qty": 6,   "Price": 300.0},
    {"sale_id": 5, "Item": "USB Cable", "Qty": 2, "Price": 10.0},
]

with engine.begin() as conn:  # engine.begin() automatically commits the transaction
    conn.execute(insert(sales_table), sample_data)

# 4. QUERY THE DATABASE IN PYTHON
query = text("""
    SELECT Item, Qty * Price AS revenue
    FROM sales
    WHERE Qty > :ming
    ORDER BY revenue DESC
""")

query_params = {"ming": 5}

with engine.connect() as conn:
    results = conn.execute(query, query_params).fetchall()
    print("RAW Python Tuples:")
    for row in results:
        print(row)

# Optional: Load directly into Pandas for ML
df = pd.read_sql(query, engine, params=query_params)
print("\nPandas DataFrame:")
print(df)



