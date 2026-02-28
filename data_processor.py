import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv, find_dotenv

# ---------------------------------------------------------
# 1. FIND AND LOAD THE .env FILE
# ---------------------------------------------------------
env_path = find_dotenv()

print("DEBUG - .env path found at:", env_path)

if not env_path:
    raise FileNotFoundError("ERROR: No .env file found. Make sure it is in the SAME folder as data_processor.py")

load_dotenv(env_path)

# ---------------------------------------------------------
# 2. READ THE POSTGRES CONNECTION URL
# ---------------------------------------------------------
conn_url = os.getenv("POSTGRES_URL")

print("DEBUG - Connection URL:", conn_url)

if conn_url is None:
    raise ValueError("ERROR: POSTGRES_URL not found in .env. Check spelling and formatting.")

# ---------------------------------------------------------
# 3. CONNECT TO POSTGRES
# ---------------------------------------------------------
engine = create_engine(conn_url)

# ---------------------------------------------------------
# 4. CSV FILES TO LOAD (SEPARATE TABLES)
# ---------------------------------------------------------
files = {
    "framesdirect.csv": "framesdirect",
    "glasses_com.csv": "glasses_com",
    "eyebuydirect.csv": "eyebuydirect"
}

print("Starting upload of separate tables...")

for file_name, table_name in files.items():
    if os.path.exists(file_name):

        df = pd.read_csv(file_name)
        df = df.dropna()

        # Upload each CSV into its own table
        df.to_sql(table_name, engine, if_exists="replace", index=False)

        print(f"Success: {file_name} uploaded to table '{table_name}'")

    else:
        print(f"File not found: {file_name}")

print("Done! Check the tables in pgAdmin.")
