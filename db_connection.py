import psycopg

conn = psycopg.connect(
    dbname="sql_practice",
    user="postgres",
    password="YOUR_NEW_PASSWORD",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM users WHERE name = %s",
    ("A",)
)

users = cursor.fetchall()

for user in users:
    print(user)

cursor.close()
conn.close()