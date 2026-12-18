
import os
import uuid
import psycopg

with psycopg.connect(
    dbname="sql_practice",
    user="postgres",
    password=os.getenv("PGPASSWORD"),
    host="localhost",
    port=5432
) as conn:

    with conn.cursor() as cursor:

        # Create audit table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_audit_log (
                id SERIAL PRIMARY KEY,
                user_id INTEGER,
                action VARCHAR(50),
                action_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create trigger function
        cursor.execute("""
            CREATE OR REPLACE FUNCTION log_user_insert()
            RETURNS TRIGGER
            LANGUAGE PLPGSQL
            AS $$
            BEGIN
                INSERT INTO user_audit_log (user_id, action)
                VALUES (NEW.id, 'USER INSERTED');

                RETURN NEW;
            END;
            $$
        """)

        # Create trigger
        cursor.execute("""
            DROP TRIGGER IF EXISTS user_insert_trigger ON users
        """)

        cursor.execute("""
            CREATE TRIGGER user_insert_trigger
            AFTER INSERT ON users
            FOR EACH ROW
            EXECUTE FUNCTION log_user_insert()
        """)

        # Insert a test user
        test_name = f"TriggerTest_{uuid.uuid4().hex[:8]}"

        cursor.execute("""
            INSERT INTO users (name, age, gender)
            VALUES (%s, %s, %s)
            RETURNING id
        """, (test_name, 25, "M"))

        user_id = cursor.fetchone()[0]

        print("Inserted user ID:", user_id)

        # Verify automatic audit entry
        cursor.execute("""
            SELECT user_id, action
            FROM user_audit_log
            WHERE user_id = %s
        """, (user_id,))

        print("Trigger audit record:", cursor.fetchone())
