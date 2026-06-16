import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
# Task 2
# Connect to the lesson database (one level up from assignment11/)
conn = sqlite3.connect("../db/lesson.db")
print("Connected to the lesson database.")
# Total price for each order = sum of price * quantity across its line items
query = """
SELECT o.order_id, SUM(price * quantity) AS total_price
FROM orders o
JOIN line_items l ON o.order_id = l.order_id
JOIN products p ON l.product_id = p.product_id
GROUP BY o.order_id;
"""

df = pd.read_sql_query(query, conn)
conn.close()
print("Order results retrieved.")


df["cumulative"] = df["total_price"].cumsum()

# Line plot: cumulative revenue vs. order_id
ax = df.plot.line(
    x="order_id",
    y="cumulative",
    color="seagreen",
    legend=False,
    title="Cumulative Revenue Over Orders",
)
ax.set_xlabel("Order ID")
ax.set_ylabel("Cumulative Revenue")
plt.tight_layout()
print("Line plot deployed.")
plt.show()
print("Line plot closed.")