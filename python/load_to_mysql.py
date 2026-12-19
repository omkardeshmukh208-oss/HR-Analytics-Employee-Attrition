
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

# Load database credentials
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = "hr_analytics"

# Read cleaned dataset
df = pd.read_csv("dataset/cleaned_hr_employee_attrition.csv")

# Create MySQL connection
connection_string = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
)

engine = create_engine(connection_string)

# Import data into MySQL
df.to_sql(
    name="employees",
    con=engine,
    if_exists="replace",
    index=False
)

print("HR dataset imported successfully!")
print("Total records imported:", len(df))

engine.dispose()
