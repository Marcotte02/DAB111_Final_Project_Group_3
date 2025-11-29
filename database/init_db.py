import sqlite3
import pandas as pd

# Connect to SQLite database (or create it if it doesn't exist)

conn = sqlite3.connect('superbowls.db')
cursor = conn.cursor()

# Create table (if it doesn't exist)

cursor.execute("""
CREATE TABLE IF NOT EXISTS superbowls (
    super_bowl_number INTEGER PRIMARY KEY,
    winner TEXT,
    winner_pts INTEGER,
    loser TEXT,
    loser_pts INTEGER,
    mvp TEXT,
    stadium TEXT,
    city TEXT,
    state TEXT,
    date TEXT,
    network TEXT,
    average_viewers REAL,
    total_viewers REAL,
    household_rating REAL,
    household_share REAL,
    ad_cost_usd INTEGER
);
""")

# Load data from CSV file 
data = pd.read_csv('../data_collection/superbowls.csv')

# Clear existing data
cursor.execute("DELETE FROM superbowls;")

# Insert data into the table
data.to_sql('superbowls', conn, if_exists='append', index=False)

# Commit changes and close the connection
conn.commit()
conn.close()

print("Database initialized and data inserted successfully.")