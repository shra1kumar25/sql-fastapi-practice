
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

        # Insert a temporary user
        cursor.execute("""
            INSERT INTO users (name, age, gender)
            VALUES (%s, %s, %s)
            RETURNING id
        """, ("TransactionTest", 25, "M"))

        user_id = cursor.fetchone()[0]
        print(f"Inserted user ID: {user_id}")

        # Rollback the transaction
        conn.rollback()
        print("Transaction rolled back!")

        # Verify that the user was not saved
        cursor.execute("""
            SELECT * FROM users
            WHERE name = %s
        """, ("TransactionTest",))

        result = cursor.fetchone()

        if result is None:
            print("Verification: User does not exist.")
        else:
            print("Verification: User exists.", result)
