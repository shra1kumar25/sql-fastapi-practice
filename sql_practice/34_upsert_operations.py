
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

        # Create table with unique username
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS upsert_users (
                id SERIAL PRIMARY KEY,
                username VARCHAR(100) UNIQUE,
                age INTEGER
            )
        """)

        # Insert or update user if username already exists
        cursor.execute("""
            INSERT INTO upsert_users (username, age)
            VALUES (%s, %s)
            ON CONFLICT (username)
            DO UPDATE SET age = EXCLUDED.age
            RETURNING id, username, age
        """, ("Rahul", 28))

        print("First operation:", cursor.fetchone())

        # Run again with updated age
        cursor.execute("""
            INSERT INTO upsert_users (username, age)
            VALUES (%s, %s)
            ON CONFLICT (username)
            DO UPDATE SET age = EXCLUDED.age
            RETURNING id, username, age
        """, ("Rahul", 30))

        print("Second operation:", cursor.fetchone())

        # Display final table data
        cursor.execute("""
            SELECT id, username, age
            FROM upsert_users
        """)

        print("Final records:", cursor.fetchall())
