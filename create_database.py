import os
import sqlite3

import pandas as pd

os.makedirs("database", exist_ok=True)

DB_PATH = "database/customer_support_analytics.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("DROP TABLE IF EXISTS ticket_updates;")
cursor.execute("DROP TABLE IF EXISTS support_tickets;")
cursor.execute("DROP TABLE IF EXISTS support_agents;")
cursor.execute("DROP TABLE IF EXISTS customers;")

cursor.execute("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    email TEXT,
    city TEXT,
    state TEXT,
    signup_date DATE
);
""")

cursor.execute("""
CREATE TABLE support_agents (
    agent_id INTEGER PRIMARY KEY,
    agent_name TEXT,
    team TEXT,
    experience_years INTEGER
);
""")

cursor.execute("""
CREATE TABLE support_tickets (
    ticket_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    agent_id INTEGER,
    created_date DATE,
    issue_category TEXT,
    priority TEXT,
    ticket_status TEXT,
    sentiment TEXT,
    customer_rating INTEGER,
    resolution_days INTEGER,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (agent_id) REFERENCES support_agents(agent_id)
);
""")

cursor.execute("""
CREATE TABLE ticket_updates (
    update_id INTEGER PRIMARY KEY,
    ticket_id INTEGER,
    update_date DATE,
    update_type TEXT,
    notes TEXT,
    FOREIGN KEY (ticket_id) REFERENCES support_tickets(ticket_id)
);
""")

csv_files = {
    "customers": "data/customers.csv",
    "support_agents": "data/support_agents.csv",
    "support_tickets": "data/support_tickets.csv",
    "ticket_updates": "data/ticket_updates.csv"
}

for table, file_path in csv_files.items():
    df = pd.read_csv(file_path)
    df.to_sql(table, conn, if_exists="append", index=False)

conn.commit()
conn.close()

print("Customer support analytics SQLite database created successfully.")