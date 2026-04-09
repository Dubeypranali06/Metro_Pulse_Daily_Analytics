import pandas as pd
import sqlite3


# Load Cleaned Data
df = pd.read_csv("cleaned_data/delhi_metro_trips.csv")

# Create Database
conn = sqlite3.connect("metro.db")

# Save Table
df.to_sql("metro_trips", conn, if_exists="replace", index=False)

print("Database Created Successfully")

conn.close()