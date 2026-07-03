import sqlite3
import pandas as pd

DATABASE_PATH = "database/customer_support_analytics.db"

query = """
SELECT
    t.ticket_id,
    t.created_date,
    c.customer_name,
    c.city,
    a.agent_name,
    a.team,
    t.issue_category,
    t.priority,
    t.ticket_status,
    t.sentiment,
    t.customer_rating,
    t.resolution_days
FROM support_tickets t
JOIN customers c ON t.customer_id = c.customer_id
JOIN support_agents a ON t.agent_id = a.agent_id
LIMIT 10;
"""

try:
    conn = sqlite3.connect(DATABASE_PATH)
    df = pd.read_sql_query(query, conn)

    print(df)
    print(f"\nTotal Rows Returned: {len(df)}")

    conn.close()

except Exception as e:
    print("Error:", e)