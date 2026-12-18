
import os
import psycopg

with psycopg.connect(
    dbname="sql_practice",
    user="postgres",
    password=os.getenv("PGPASSWORD"),
    host="localhost",
    port=5432
) as conn:

    with conn.cursor() as cursor:

        # Create a SQL view
        cursor.execute("""
            CREATE OR REPLACE VIEW user_details AS
            SELECT id, name, age, gender
            FROM users
        """)

        # Retrieve data using the view
        cursor.execute("""
            SELECT * FROM user_details
            ORDER BY id
        """)

        print("User Details from SQL View:")

        for row in cursor.fetchall():
            print(row)
