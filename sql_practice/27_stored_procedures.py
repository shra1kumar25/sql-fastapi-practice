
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

        # Create a stored procedure
        cursor.execute("""
            CREATE OR REPLACE PROCEDURE add_user(
                p_name VARCHAR(50),
                p_age INTEGER,
                p_gender VARCHAR(10)
            )
            LANGUAGE SQL
            AS $$
                INSERT INTO users (name, age, gender)
                VALUES (p_name, p_age, p_gender);
            $$
        """)

        # Call the stored procedure
        cursor.execute("""
            CALL add_user(%s, %s, %s)
        """, ("StoredProcUser", 28, "M"))

        print("Stored procedure executed successfully!")

        # Verify inserted user
        cursor.execute("""
            SELECT id, name, age, gender
            FROM users
            WHERE name = %s
            ORDER BY id DESC
            LIMIT 1
        """, ("StoredProcUser",))

        print("Inserted user:", cursor.fetchone())
