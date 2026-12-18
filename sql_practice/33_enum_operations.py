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

        # Create ENUM type
        cursor.execute("""
            DO $$
            BEGIN
                CREATE TYPE user_status AS ENUM (
                    'active',
                    'inactive',
                    'blocked'
                );
            EXCEPTION
                WHEN duplicate_object THEN NULL;
            END
            $$;
        """)

        # Create table using ENUM
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS enum_users (
                id SERIAL PRIMARY KEY,
                username VARCHAR(100),
                status user_status
            )
        """)

        # Insert user
        cursor.execute("""
            INSERT INTO enum_users (username, status)
            VALUES (%s, %s)
            RETURNING id
        """, ("Rahul", "active"))

        user_id = cursor.fetchone()[0]
        print("Inserted user ID:", user_id)

        # Retrieve user
        cursor.execute("""
            SELECT username, status
            FROM enum_users
            WHERE id = %s
        """, (user_id,))

        print("User details:", cursor.fetchone())

        # Search active users
        cursor.execute("""
            SELECT username
            FROM enum_users
            WHERE status = 'active'
        """)

        print("Active users:", cursor.fetchall())