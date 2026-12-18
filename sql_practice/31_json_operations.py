
import os
import json
import psycopg

with psycopg.connect(
    dbname="sql_practice",
    user="postgres",
    password=os.getenv("PGPASSWORD"),
    host="localhost",
    port=5432
) as conn:

    with conn.cursor() as cursor:

        # Create a table with JSONB column
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_profiles_json (
                id SERIAL PRIMARY KEY,
                username VARCHAR(100),
                profile JSONB
            )
        """)

        # Insert JSON data
        profile_data = {
            "skills": ["Python", "FastAPI", "PostgreSQL"],
            "experience": 4,
            "active": True
        }

        cursor.execute("""
            INSERT INTO user_profiles_json (username, profile)
            VALUES (%s, %s)
            RETURNING id
        """, ("Rahul", json.dumps(profile_data)))

        user_id = cursor.fetchone()[0]
        print("Inserted profile ID:", user_id)

        # Retrieve JSON data
        cursor.execute("""
            SELECT username, profile
            FROM user_profiles_json
            WHERE id = %s
        """, (user_id,))

        username, profile = cursor.fetchone()

        print("Username:", username)
        print("Profile:", profile)

        # Query a specific JSON value
        cursor.execute("""
            SELECT profile->>'experience'
            FROM user_profiles_json
            WHERE id = %s
        """, (user_id,))

        print("Experience:", cursor.fetchone()[0])
