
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

        # Create practice table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS delete_demo (
                id SERIAL PRIMARY KEY,
                username VARCHAR(100),
                age INTEGER
            )
        """)

        # Insert sample user
        cursor.execute("""
            INSERT INTO delete_demo (username, age)
            VALUES (%s, %s)
            RETURNING id
        """, ("Rahul", 28))

        user_id = cursor.fetchone()[0]
        print("Inserted user ID:", user_id)

        # Delete user and return deleted details
        cursor.execute("""
            DELETE FROM delete_demo
            WHERE id = %s
            RETURNING id, username, age
        """, (user_id,))

        print("Deleted record:", cursor.fetchone())

        # Verify remaining records
        cursor.execute("SELECT * FROM delete_demo")
        print("Remaining records:", cursor.fetchall())
