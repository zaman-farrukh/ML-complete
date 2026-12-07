import pandas as pd
from sqlalchemy import create_engine, text


engine = create_engine("sqlite:///demo.db")
df = pd.DataFrame({
    "Item": ['Rice', 'Oil', 'Tea'],
    "Qty": [5, 2, 9],
    "Price": [250, 150, 200]
})

df.to_sql("sales", engine, index=False, if_exists="replace")
