-- The seven query shapes that answer most questions about a table. Replace the table and column names.

-- 1. Look first: a few rows, every column
SELECT * FROM orders LIMIT 10;

-- 2. Count and total by group
SELECT customer, COUNT(*) AS orders, SUM(amount) AS total
FROM orders
GROUP BY customer
ORDER BY total DESC;

-- 3. Only some groups: HAVING filters after grouping, WHERE before
SELECT customer, COUNT(*) AS orders
FROM orders
WHERE created >= '2025-01-01'
GROUP BY customer
HAVING COUNT(*) >= 5;

-- 4. Join two tables. LEFT JOIN keeps rows with no match
SELECT o.id, o.amount, c.name
FROM orders o
LEFT JOIN customers c ON c.id = o.customer_id;

-- 5. Find rows with no match (customers who never ordered)
SELECT c.*
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL;

-- 6. Duplicates
SELECT email, COUNT(*) FROM customers GROUP BY email HAVING COUNT(*) > 1;

-- 7. By month
SELECT strftime('%Y-%m', created) AS month, SUM(amount) AS total   -- SQLite. In Postgres: to_char(created, 'YYYY-MM')
FROM orders
GROUP BY month
ORDER BY month;
