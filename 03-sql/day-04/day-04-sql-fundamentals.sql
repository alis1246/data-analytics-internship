CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    city VARCHAR(50),
    email VARCHAR(150) UNIQUE
);

CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date DATE NOT NULL,
    amount NUMERIC(10,2) CHECK (amount >= 0),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

INSERT INTO customers (customer_name, city, email)
VALUES 
('Rahul Sharma', 'Vadodara', 'rahul@example.com'),
('Priya Patel', 'Ahmedabad', 'priya@example.com'),
('Karan Mehta', 'Surat', 'karan@example.com'),
('Neha Shah', 'Vadodara', 'neha@example.com'),
('Aarav Desai', 'Rajkot', 'aarav@example.com');

INSERT INTO orders (customer_id, order_date, amount)
VALUES 
(1, DATE '2026-12-01', 5000.00::NUMERIC),
(1, DATE '2026-12-02', 2500.00::NUMERIC),
(2, DATE '2026-12-02', 3000.00::NUMERIC),
(3, DATE '2026-12-03', 4500.00::NUMERIC),
(4, DATE '2026-12-03', 1800.00::NUMERIC),
(2, DATE '2026-12-04', 2200.00::NUMERIC);

-- Q6. Display all customer records to verify that the customers table exists.
SELECT * FROM customers;

-- Q7. Display all order records to verify that the orders table exists.
SELECT * FROM orders;

-----invalid constraints------

-- customer_id 99 does not exist.
INSERT INTO orders (customer_id, order_date, amount)
VALUES (99, DATE '2026-12-05', 1000);

-- rahul@example.com already exists.
INSERT INTO customers (customer_name, city, email)
VALUES ('Another Rahul', 'Surat', 'rahul@example.com');

-- amount cannot be negative.
INSERT INTO orders (customer_id, order_date, amount)
VALUES (1, DATE '2026-12-05', -500);


---------------------------------insert, update, delete--------------------------------

-- insert into customers
INSERT INTO customers (customer_name, city, email)
VALUES ('Ishita Patel', 'Vadodara', 'ishita@example.com'),
('Rohan Shah', 'Ahmedabad', 'rohan@example.com');

-- insert into orders
INSERT INTO orders (customer_id, order_date, amount)
VALUES (1, DATE '2026-12-04', 6500);

-- customer 3's city to Mumbai.
UPDATE customers SET city = 'Mumbai'
WHERE customer_id = 3
RETURNING *;

-- change order 2's amount to 3000.
UPDATE orders SET amount = 3000 WHERE order_id = 2;

-- delete customer 5 
DELETE FROM customers WHERE customer_id = 5;

-- change customer 4's city to Pune
UPDATE customers SET city = 'Pune' WHERE customer_id = 4 returning *;

/*
DELETE vs TRUNCATE vs DROP (reference)
DELETE FROM table_name WHERE condition;  -- removes selected rows
TRUNCATE TABLE table_name;               -- removes all rows efficiently
DROP TABLE table_name;                   -- removes the table itself
Do not execute TRUNCATE or DROP for this practice database.
*/

/* ================================================================
   PART 6 — SELECT, DISTINCT, ALIASES AND CALCULATED COLUMNS
   ================================================================
*/

-- every column and every row from the customers table.
SELECT * FROM customers;

-- only customer names & email.
SELECT customer_name, email FROM customers;

-- customer names and their cities.
SELECT customer_name, city FROM customers;

-- each city only once.
SELECT DISTINCT city FROM customers;

-- display each unique combination of city and customer name.
SELECT DISTINCT city, customer_name FROM customers;

-- count the number of distinct cities represented in the customers table.
SELECT COUNT(DISTINCT city) AS unique_city_count FROM customers;

-- customer names with a clearer column heading.
SELECT customer_name AS full_name FROM customers;

-- order amount and a calculated amount including 10% tax.
SELECT order_id, amount, amount * 1.10 AS amount_with_tax FROM orders;

-- each order amount after a fixed discount of 200.
SELECT order_id, amount, amount - 200 AS amount_after_discount FROM orders;

-- customer IDs and names, sorted later in the sorting section.
SELECT customer_id, customer_name FROM customers;

-- amount divided by 2, labelled half_amount
select amount, amount/2 as half_amount from orders;

/* ================================================================
   PART 7 — WHERE AND FILTERING CONDITIONS
   ================================================================
*/

-- all customers who live in Vadodara.
SELECT * FROM customers WHERE city = 'Vadodara';

-- all customers who do not live in ahmedabad.
SELECT * FROM customers WHERE city <> 'Ahmedabad';

-- orders with an amount greater than 3000.
SELECT * FROM orders WHERE amount > 3000;

-- orders with an amount less than or equal to 3000.
SELECT * FROM orders WHERE amount <= 3000;

-- orders placed on or after 2 December 2026.
SELECT * FROM orders WHERE order_date >= DATE '2026-12-02';

-- customer from vadodara whose name is rahul sharma.
SELECT * FROM customers WHERE city = 'Vadodara' AND customer_name LIKE 'Rahul Sharma';

-- customers who live in either Vadodara or Ahmedabad using OR.
SELECT * FROM customers WHERE city = 'Vadodara' OR city = 'Ahmedabad';

-- orders above ₹2,000 and below ₹5,000.
SELECT * FROM orders WHERE amount > 2000 AND amount < 5000;

-- customers whose city is Vadodara, Ahmedabad, or Surat.
SELECT * FROM customers WHERE city IN ('Vadodara', 'Ahmedabad', 'Surat');

-- orders whose amounts are between 2500 and 5000
SELECT * FROM orders WHERE amount between 2500 AND 5000;

-- customers whose names begin with the letter A.
SELECT * FROM customers WHERE customer_name LIKE 'A%';

-- customers whose names end with the letter a.
SELECT * FROM customers WHERE customer_name LIKE '%a';

-- customers whose names contain the text 'Patel'.
SELECT * FROM customers WHERE customer_name LIKE '%Patel%';

-- customers whose email address is missing.
SELECT * FROM customers WHERE email IS NULL;

-- orders above 2000 placed on or after 3 December 2026.
SELECT * FROM orders WHERE amount > 2000 AND order_date >= '2026-12-03';

-- orders from 2–4 December with amount greater than 2500.
SELECT * FROM orders
WHERE order_date BETWEEN DATE '2026-12-02' AND DATE '2026-12-04' AND amount > 2500;


/* ================================================================
   PART 8 — ORDER BY, LIMIT AND OFFSET
   ================================================================
*/

-- customers in ascending order of their names.
SELECT * FROM customers ORDER BY customer_name;

-- customers sorted by city in descending order
SELECT * FROM customers ORDER BY city DESC;

-- orders from highest amount to lowest amount.
SELECT * FROM orders ORDER BY amount DESC;

-- customers sorted by city, then by customer name.
SELECT * FROM customers ORDER BY city ASC, customer_name ASC;

-- orders from newest date to oldest date.
SELECT * FROM orders ORDER BY order_date DESC;

-- three highest-value orders.
SELECT * FROM orders ORDER BY amount DESC, order_id ASC LIMIT 3;

-- two lowest-value orders.
SELECT * FROM orders ORDER BY amount ASC, order_id ASC LIMIT 2;

-- five recently placed orders.
SELECT * FROM orders ORDER BY order_date DESC LIMIT 5;

-- top three orders with an amount greater than ₹2,000.
SELECT * FROM orders WHERE amount > 2000 LIMIT 3;

-- third-highest order by amount (one row after skipping two).
SELECT * FROM orders ORDER BY order_id ASC LIMIT 3 OFFSET 3;

-- find the two most recent orders, using order_id to break date ties.
SELECT * FROM orders ORDER BY order_date DESC, order_id DESC LIMIT 2;

/* order above 2000, sorted by amount descending, 
skipping the first two records and returning the next two. */
SELECT * FROM orders WHERE amount > 2000 ORDER BY amount LIMIT 2 OFFSET 2;


/* ================================================================
   PART 9 - Aggregate Functions
   ================================================================
*/

-- count the total number of customers.
select count(*) from customers;

-- count the total number of orders.
select count(*) from orders;

-- calculate total order revenue.
select sum(amount) as total_revenue from orders;

-- calculate the average order value rounded to two decimals.
select round(avg(amount), 2) as avg_order_value from orders;

-- find the highest order amount.
select max(amount) from orders;

-- find the lowest order amount.
select min(amount) from orders;

-- count the number of unique customer cities.
select count(distinct city) from customers;

-- calculate total revenue from orders above ₹3,000.
select sum(amount) from orders where amount > 3000;

-- count orders placed on December 4, 2026.
select count(*) from orders where order_date = '2026-12-04';

-- find the average order amount for orders below ₹5,000.
select avg(amount) from orders where amount < 5000;

-- find the earliest and latest order dates.
select min(order_date) as earliest_order, max(order_date) as latest_order from orders; 

-- generate a summary containing total orders, revenue, average order value, minimum order and maximum order in one query.
select count(*) as total_orders, sum(amount) as revenue, avg(amount) as AOV, 
	min(order_date) as earliest_order, max(amount) as max_order from orders;


/* Total number of customers. Total number of orders. Total revenue. Average order value. 
Highest transaction. Lowest transaction. Number of unique customer cities. */


/* ================================================================
   PART 10 - GROUPYBY AND HAVING
   ================================================================
*/

-- Q1. Count the number of customers in each city.
SELECT city, COUNT(*) AS total_customers FROM customers GROUP BY city;

-- Q2. Count the number of orders placed by each customer.
SELECT customer_id, COUNT(*) AS total_orders FROM orders GROUP BY customer_id;

-- Q3. Calculate the total spending of each customer.
SELECT customer_id, SUM(amount) AS total_spending FROM orders GROUP BY customer_id;

-- Q4. Calculate the average order amount for each customer.
SELECT customer_id, ROUND(AVG(amount), 2) AS average_order FROM orders GROUP BY customer_id;

-- Q5. Find the highest and lowest order amount for each customer.
SELECT customer_id, MAX(amount) AS highest_order, MIN(amount) AS lowest_order 
FROM orders GROUP BY customer_id;

-- Q6. Calculate total revenue generated on each date.
SELECT order_date, SUM(amount) AS daily_revenue FROM orders GROUP BY order_date;

-- Q7. Count the number of orders placed on each date.
SELECT order_date, COUNT(*) AS total_orders FROM orders GROUP BY order_date;

-- Q8. Calculate the total number of orders for each customer on each date.
SELECT customer_id, order_date, COUNT(*) AS total_orders FROM orders
GROUP BY customer_id, order_date;

-- Q9. Calculate the total number of orders and total spending for each customer.
SELECT customer_id, COUNT(*) AS total_orders, SUM(amount) AS total_spending
FROM orders GROUP BY customer_id;

-- Q10. Find customers who have placed more than one order.
SELECT customer_id, COUNT(*) AS total_orders FROM orders GROUP BY customer_id HAVING COUNT(*) > 1;

-- Q11. Find customers whose total spending exceeds 5000.
SELECT customer_id, SUM(amount) AS total_spending FROM orders
GROUP BY customer_id HAVING SUM(amount) > 5000;

-- Q12. Find dates on which total revenue exceeded 5000.
SELECT order_date, SUM(amount) AS daily_revenue FROM orders
GROUP BY order_date HAVING SUM(amount) > 5000;

-- Q13. Find cities having more than one customer.
SELECT city, COUNT(*) AS total_customers FROM customers GROUP BY city HAVING COUNT(*) > 1;

-- Q14. Calculate spending per customer using only orders above 2000.
SELECT customer_id, SUM(amount) AS total_spending FROM orders
WHERE amount > 2000 GROUP BY customer_id;

-- Q15. Find customers who have at least two orders and total spending above 5000.
SELECT customer_id, COUNT(*) AS total_orders, SUM(amount) AS total_spending FROM orders
GROUP BY customer_id HAVING COUNT(*) >= 2 AND SUM(amount) > 5000;

-- Display Customer ID, Number of orders, Total spending, Average order value, Highest order amount




