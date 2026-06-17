import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Task 1
    # Connect to the lesson database (one level up from assignment11/)
conn = sqlite3.connect("../db/lesson.db")
print("Connected to the lesson database.")

    # Revenue per employee = sum of price * quantity across their orders
query = """
SELECT last_name, SUM(price * quantity) AS revenue
FROM employees e
JOIN orders o ON e.employee_id = o.employee_id
JOIN line_items l ON o.order_id = l.order_id
JOIN products p ON l.product_id = p.product_id
GROUP BY e.employee_id;
"""

employee_results = pd.read_sql_query(query, conn)
conn.close()

print("Employee results retrieved.")

# deploy Bar chart: last name on x, revenue on y
ax = employee_results.plot.bar(
    x="last_name",
    y="revenue",
    title="Revenue per Employee",
    color="skyblue",
    legend=False,
)
ax.set_xlabel("Employee")
ax.set_ylabel("Revenue")
plt.tight_layout()
print("Bar chart deployed")
plt.show()
print("Bar Chart closed")

