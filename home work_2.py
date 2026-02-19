import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

def print_rows(title, rows):
    print(f"\n{title}")
    for row in rows:
        print(row)

cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")

cursor.execute("""
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    price REAL
)
""")

cursor.execute("""
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    order_date TEXT,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
""")

cursor.execute("""
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    qty INTEGER,
    FOREIGN KEY(order_id) REFERENCES orders(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
)
""")

users = [("Alice","alice@example.com"),("Bob","bob@example.com"),("Charlie","charlie@example.com")]
cursor.executemany("INSERT INTO users (name,email) VALUES (?,?)", users)

products = [("Product A", 10.0), ("Product B", 20.0), ("Product C", 30.0)]
cursor.executemany("INSERT INTO products (title,price) VALUES (?,?)", products)

orders = [(1,"2026-01-01"),(2,"2026-01-02"),(1,"2026-01-03")]
cursor.executemany("INSERT INTO orders (user_id,order_date) VALUES (?,?)", orders)

order_items = [
    (1,1,2),
    (1,2,1),
    (2,2,3),
    (3,3,1),
    (3,1,1)
]
cursor.executemany("INSERT INTO order_items (order_id,product_id,qty) VALUES (?,?,?)", order_items)
conn.commit()

cursor.execute("SELECT AVG(price), MIN(price), MAX(price) FROM products")
print_rows("Статистика цен товаров (avg, min, max)", cursor.fetchall())

cursor.execute("""
SELECT id, title, price FROM products
WHERE id = (
    SELECT product_id
    FROM order_items
    GROUP BY product_id
    ORDER BY SUM(qty) DESC
    LIMIT 1
)
""")
print_rows("Самый популярный товар", cursor.fetchall())

cursor.execute("""
WITH user_totals AS (
    SELECT u.id, u.name, IFNULL(SUM(p.price * oi.qty),0) AS total_spent
    FROM users u
    LEFT JOIN orders o ON u.id = o.user_id
    LEFT JOIN order_items oi ON o.id = oi.order_id
    LEFT JOIN products p ON oi.product_id = p.id
    GROUP BY u.id
),
avg_total AS (
    SELECT AVG(total_spent) AS avg_spent FROM user_totals
)
SELECT ut.id, ut.name, ut.total_spent
FROM user_totals ut, avg_total
WHERE ut.total_spent > avg_total.avg_spent
""")
print_rows("Пользователи, потратившие выше среднего", cursor.fetchall())

conn.close()