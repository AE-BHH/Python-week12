import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


# Task 1: Task 1: Plotting with Pandas


conn = sqlite3.connect("../db/lesson.db")

cursor = conn.cursor()


query = "SELECT last_name, SUM(price * quantity) AS revenue FROM employees e JOIN orders o ON e.employee_id = o.employee_id JOIN line_items l ON o.order_id = l.order_id JOIN products p ON l.product_id = p.product_id GROUP BY e.employee_id;"


df = pd.read_sql_query(query, conn)
# print(df.head(10))

df.plot(
    x="last_name",
    y="revenue",
    kind="bar",
    title="Revenue Chart Based on Employees",
)

plt.show()
