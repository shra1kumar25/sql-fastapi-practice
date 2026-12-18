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

        cursor.execute(
            """
            SELECT
                COUNT(*) AS total_users,
                SUM(age) AS total_age,
                AVG(age) AS average_age,
                MAX(age) AS maximum_age,
                MIN(age) AS minimum_age
            FROM users
            """
        )

        result = cursor.fetchone()

        print("Total users:", result[0])
        print("Total age:", result[1])
        print("Average age:", result[2])
        print("Maximum age:", result[3])
        print("Minimum age:", result[4])
