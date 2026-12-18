# SQL Practice – Python, FastAPI & PostgreSQL

## 1. Project Information

- **Project:** SQL FastAPI Practice
- **Database:** PostgreSQL
- **Language:** Python
- **Backend:** FastAPI
- **Purpose:** Learn SQL fundamentals and integrate PostgreSQL with Python and FastAPI.

## 2. Database and Table Creation

```sql
CREATE DATABASE sql_practice;

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    gender VARCHAR(10)
);
```

## 3. Insert Records – INSERT

```sql
INSERT INTO users (name, age, gender)
VALUES
('A', 10, 'F'),
('B', 15, 'M'),
('C', 20, 'F'),
('D', 30, 'M');
```

Output: `INSERT 0 4`

## 4. Retrieve Records – SELECT

```sql
SELECT * FROM users;
```

Retrieves all records from the users table.

## 5. Filter Records – WHERE

```sql
SELECT * FROM users
WHERE name = 'A';
```

Retrieves only user A.

## 6. Multiple Conditions – OR

```sql
SELECT * FROM users
WHERE name = 'A' OR name = 'B';
```

Retrieves A or B.

## 7. Multiple Conditions – AND

```sql
SELECT * FROM users
WHERE gender = 'F' AND age <= 15;
```

Both conditions must be true.

## 8. Comparison Operators

```sql
SELECT * FROM users WHERE age > 15;
SELECT * FROM users WHERE age < 20;
SELECT * FROM users WHERE age >= 15;
SELECT * FROM users WHERE age <= 15;
SELECT * FROM users WHERE age = 15;
```

## 9. Update Records – UPDATE

```sql
UPDATE users
SET age = 12
WHERE name = 'A';
```

Output: `UPDATE 1`

## 10. Delete Records – DELETE

```sql
DELETE FROM users
WHERE name = 'D';
```

Output: `DELETE 1`

## 11. Sorting – ORDER BY

Ascending order:

```sql
SELECT * FROM users
ORDER BY age ASC;
```

Descending order:

```sql
SELECT * FROM users
ORDER BY age DESC;
```

## 12. Limit Records – LIMIT

```sql
SELECT * FROM users
ORDER BY age ASC
LIMIT 2;
```

Returns only two records.

## 13. Count Records – COUNT

```sql
SELECT COUNT(*) FROM users;
```

Counts the total number of records.

## 14. Group Records – GROUP BY

```sql
SELECT gender, COUNT(*)
FROM users
GROUP BY gender;
```

Groups users by gender and counts each group.

## 15. Filter Groups – HAVING

```sql
SELECT gender, COUNT(*)
FROM users
GROUP BY gender
HAVING COUNT(*) > 1;
```

Returns groups containing more than one record.

## 16. Unique Values – DISTINCT

```sql
SELECT DISTINCT gender
FROM users;
```

Returns unique gender values.

## 17. Multiple Values – IN

```sql
SELECT * FROM users
WHERE name IN ('A', 'C');
```

An alternative to multiple OR conditions.

## 18. Range Filtering – BETWEEN

```sql
SELECT * FROM users
WHERE age BETWEEN 12 AND 18;
```

Returns records within the specified inclusive range.

## 19. Pattern Matching – LIKE

```sql
SELECT * FROM users
WHERE name LIKE 'A%';
```

Searches for names starting with A.

- `%` – Zero or more characters.
- `_` – Exactly one character.

## 20. Find Missing Values – IS NULL

```sql
SELECT * FROM users
WHERE gender IS NULL;
```

Finds records with missing gender values.

## 21. Find Available Values – IS NOT NULL

```sql
SELECT * FROM users
WHERE gender IS NOT NULL;
```

Finds records where gender is available.

## 22. Combined SQL Challenge

Requirement:
- Gender must be F.
- Age must be greater than 10.
- Sort by age in descending order.

```sql
SELECT * FROM users
WHERE gender = 'F' AND age > 10
ORDER BY age DESC;
```

Expected result:

| ID | Name | Age | Gender |
|---|---|---|---|
| 3 | C | 20 | F |
| 1 | A | 12 | F |

## 23. Concepts Practised

- SQL CRUD operations
- SELECT and WHERE
- AND and OR
- Comparison operators
- ORDER BY
- LIMIT
- COUNT
- GROUP BY and HAVING
- DISTINCT
- IN and BETWEEN
- LIKE
- IS NULL and IS NOT NULL

## 24. Next Learning Objectives

1. Python and PostgreSQL integration using psycopg.
2. FastAPI CRUD operations.
3. PostgreSQL database connectivity.
4. Virtual environments (venv).
5. Six FastAPI instances using ports 8000–8005.
6. Docker and CI/CD fundamentals.

