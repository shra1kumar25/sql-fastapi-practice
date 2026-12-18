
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

        # Create a PostgreSQL function
        cursor.execute("""
            CREATE OR REPLACE FUNCTION get_user_count()
            RETURNS INTEGER
            LANGUAGE SQL
            AS $$
                SELECT COUNT(*)::INTEGER FROM users;
            $$
        """)

        # Call the function from Python
        cursor.execute("SELECT get_user_count()")

        result = cursor.fetchone()[0]

        print("Total users:", result)
