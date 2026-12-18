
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

        # Create table with PostgreSQL ARRAY column
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_skills (
                id SERIAL PRIMARY KEY,
                username VARCHAR(100),
                skills TEXT[]
            )
        """)

        # Insert array data
        skills = ["Python", "FastAPI", "PostgreSQL"]

        cursor.execute("""
            INSERT INTO user_skills (username, skills)
            VALUES (%s, %s)
            RETURNING id
        """, ("Rahul", skills))

        user_id = cursor.fetchone()[0]
        print("Inserted user ID:", user_id)

        # Retrieve array data
        cursor.execute("""
            SELECT username, skills
            FROM user_skills
            WHERE id = %s
        """, (user_id,))

        username, user_skills = cursor.fetchone()

        print("Username:", username)
        print("Skills:", user_skills)

        # Search users who have Python skill
        cursor.execute("""
            SELECT username, skills
            FROM user_skills
            WHERE skills @> ARRAY['Python']::TEXT[]
        """)

        print("\nUsers with Python skill:")

        for row in cursor.fetchall():
            print(row)
