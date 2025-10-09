import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


# Task 1: Task 1: Plotting with Pandas


conn = sqlite3.connect("../db/lesson.db")

cursor = conn.cursor()

query = "SELECT o.order_id, SUM(p.price * li.quantity) AS total_price FROM orders o JOIN line_items li ON o.order_id = li.order_id JOIN products p ON li.product_id = p.product_id GROUP BY o.order_id;"

# cursor.execute(query)
# print(cursor.fetchall())

df = pd.read_sql_query(query, conn)
# print(df.head())


def cumulative(row):
    total_above = df["total_price"][0 : row.name + 1]
    return total_above.sum()


df["cumulative"] = df.apply(cumulative, axis=1)

print(df.head())

df.plot(
    x="cumulative",
    y="order_id",
    kind="line",
    title="Cumulative Revenue Based On Order ID",
)

plt.show()
