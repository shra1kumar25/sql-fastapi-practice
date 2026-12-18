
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

        # Create a normal index on user name
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_users_name
            ON users(name)
        """)

        # Remove the redundant unique index
        cursor.execute("""
            DROP INDEX IF EXISTS idx_constraint_users_email
        """)

        # Create a normal index on age
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_constraint_users_age
            ON constraint_users_demo(age)
        """)

        # Verify indexes
        cursor.execute("""
            SELECT indexname, indexdef
            FROM pg_indexes
            WHERE tablename IN ('users', 'constraint_users_demo')
            ORDER BY indexname
        """)

        print("Created and Existing Indexes:")

        for row in cursor.fetchall():
            print(row)
