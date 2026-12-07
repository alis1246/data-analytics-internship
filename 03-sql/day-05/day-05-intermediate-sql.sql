select * from customers;
select * from orders;

SELECT
    customers.customer_id,
    customers.customer_name,
    customers.city,
    orders.order_id,
    orders.order_date,
    orders.amount
FROM customers
INNER JOIN orders
    ON customers.customer_id = orders.customer_id;

/* ================================================================
   PART 1 - INNER JOIN
   ================================================================
*/

-- display all orders along with the corresponding customer names.
SELECT c.customer_name, o.order_id, o.order_date, o.amount
FROM customers c INNER JOIN orders o ON c.customer_id = o.customer_id;

-- display customer names, cities and their order amounts.
SELECT c.customer_name, c.city, o.amount FROM customers c 
INNER JOIN orders o ON c.customer_id = o.customer_id;

-- find all orders placed by Rahul Sharma.
SELECT c.customer_name, o.order_id, o.amount FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
WHERE c.customer_name = 'Rahul Sharma';

-- find orders with an amount greater than 3000 and display customer names.
SELECT c.customer_name, o.order_id, o.amount FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id WHERE o.amount > 3000;

-- display all orders sorted by amount in descending order.
SELECT c.customer_name, o.order_id, o.amount FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id ORDER BY o.amount DESC;

-- calculate total spending for each customer.
SELECT c.customer_id, c.customer_name, SUM(o.amount) AS total_spending
FROM customers c INNER JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;

-- count the number of orders placed by each customer.
SELECT c.customer_id, c.customer_name, COUNT(o.order_id) AS total_orders
FROM customers c INNER JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;

-- find the average order amount for each customer.
SELECT c.customer_name, ROUND(AVG(o.amount), 2) AS average_order_amount
FROM customers c INNER JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;

-- independent query
select c.customer_name, c.city, count(o.order_id) as total_orders, 
sum(o.amount) as total_revenue, avg(o.amount) as avg_order_amount
from customers c inner join orders o on c.customer_id = o.customer_id
group by c.customer_id, c.customer_name, c.city
having sum(o.amount) > 5000 order by total_revenue desc; 


/* ================================================================
   PART 2 - LEFT JOIN & RIGHT JOIN
   ================================================================
*/

-- display all customers and their order details, including customers without orders.
SELECT c.customer_name, o.order_id, o.amount FROM customers c LEFT JOIN orders o 
ON c.customer_id = o.customer_id;

-- find customers who have never placed an order.
SELECT c.customer_id, c.customer_name FROM customers c LEFT JOIN orders o
ON c.customer_id = o.customer_id WHERE o.order_id IS NULL;

-- count the number of orders placed by every customer, including zero-order customers.
SELECT c.customer_name, COUNT(o.order_id) AS total_orders 
FROM customers c LEFT JOIN orders o
ON c.customer_id = o.customer_id GROUP BY c.customer_id, c.customer_name;

-- calculate total spending for every customer, including customers with no orders.
SELECT c.customer_name, COALESCE(SUM(o.amount), 0) AS total_spending
FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;

-- display all orders with their corresponding customer names using RIGHT JOIN.
SELECT c.customer_name, o.order_id, o.amount FROM customers c RIGHT JOIN orders o
ON c.customer_id = o.customer_id;

-- display all customers and only their orders above 4000.
SELECT c.customer_name, o.order_id, o.amount FROM customers c LEFT JOIN orders o
ON c.customer_id = o.customer_id AND o.amount > 4000;

-- find customers who have at least one order below 3000.
SELECT DISTINCT c.customer_id, c.customer_name FROM customers c INNER JOIN orders o
ON c.customer_id = o.customer_id WHERE o.amount < 3000;

-- find customers whose total spending exceeds 5000, including all customer details.
SELECT c.customer_id, c.customer_name, c.city, SUM(o.amount) AS total_spending
FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name, c.city HAVING COALESCE(SUM(o.amount), 0) > 5000;

-- independent query
select c.customer_id, c.customer_name, c.city, c.email, 
count(o.order_id) as total_orders, coalesce(sum(o.amount), 0) as total_spending
from customers c left join orders o on c.customer_id = o.customer_id
group by c.customer_id, c.customer_name, c.city, c.email order by total_spending desc;


/* ================================================================
   PART 3 - CROSS JOIN & SELF JOIN
   ================================================================
*/

CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    manager_id INTEGER,
    FOREIGN KEY (manager_id) REFERENCES employees(employee_id)
);

INSERT INTO employees (employee_id, employee_name, manager_id)
VALUES
(1, 'Amit Sharma', NULL),
(2, 'Riya Patel', 1),
(3, 'Karan Mehta', 1),
(4, 'Neha Shah', 2),
(5, 'Rahul Desai', 2);

SELECT
    e.employee_name AS employee,
    m.employee_name AS manager
FROM employees e
LEFT JOIN employees m
    ON e.manager_id = m.employee_id;

-- generate every possible customer and campaign combination.
SELECT c.customer_name, p.campaign_name FROM customers c
CROSS JOIN (
    VALUES ('Diwali Sale'), ('New Year Sale'), ('Winter Sale')
) AS p(campaign_name);

-- generate every combination of customers and three membership levels.
SELECT c.customer_name, m.membership_level FROM customers c
CROSS JOIN (
    VALUES ('Basic'), ('Silver'), ('Gold')
) AS m(membership_level);

-- count the total number of customer-campaign combinations.
SELECT COUNT(*) AS total_combinations FROM customers c
CROSS JOIN (
    VALUES ('Diwali'), ('New Year'), ('Winter')
) AS p(campaign_name);

-- find pairs of customers who live in the same city.
SELECT c1.customer_name AS customer_1, c2.customer_name AS customer_2, c1.city
FROM customers c1 INNER JOIN customers c2 ON c1.city = c2.city
WHERE c1.customer_id < c2.customer_id;

-- find all employees and their corresponding managers.
SELECT e.employee_name AS employee, m.employee_name AS manager
FROM employees e LEFT JOIN employees m ON e.manager_id = m.employee_id;

-- find employees who report directly to Amit Sharma.
SELECT e.employee_name AS employee, m.employee_name AS manager
FROM employees e INNER JOIN employees m ON e.manager_id = m.employee_id
WHERE m.employee_name = 'Amit Sharma';

-- find pairs of employees who report to the same manager.
SELECT e1.employee_name AS employee_1, e2.employee_name AS employee_2,
m.employee_name AS common_manager
FROM employees e1 INNER JOIN employees e2 ON e1.manager_id = e2.manager_id
INNER JOIN employees m ON e1.manager_id = m.employee_id 
WHERE e1.employee_id < e2.employee_id;

-- find customers who share their city with at least one other customer.
SELECT DISTINCT c1.customer_id, c1.customer_name, c1.city
FROM customers c1 INNER JOIN customers c2 ON c1.city = c2.city
WHERE c1.customer_id <> c2.customer_id;

-- independent query
select e1.employee_name AS employee_1, e2.employee_name AS employee_2 
from employees e1 inner join employees e2 on e1.employee_id = e2.employee_id;


/* ================================================================
   PART 4 - Subqueries and Correlated Subqueries
   ================================================================
*/

-- find all orders whose amount is greater than the average order amount.
SELECT *
FROM orders
WHERE amount > (
    SELECT AVG(amount)
    FROM orders
);

-- find the order or orders with the highest amount.
SELECT *
FROM orders
WHERE amount = (
    SELECT MAX(amount)
    FROM orders
);

-- find customers who have placed at least one order using IN.
SELECT *
FROM customers
WHERE customer_id IN (
    SELECT customer_id
    FROM orders
);

-- find customers who have never placed an order using NOT IN.
SELECT *
FROM customers
WHERE customer_id NOT IN (
    SELECT customer_id
    FROM orders
);

-- calculate total spending per customer and display only customers spending above 5000.
SELECT *
FROM (
    SELECT
        customer_id,
        SUM(amount) AS total_spending
    FROM orders
    GROUP BY customer_id
) AS summary
WHERE total_spending > 5000;

-- find customers whose number of orders is greater than one using a derived table.
SELECT *
FROM (
    SELECT
        customer_id,
        COUNT(*) AS total_orders
    FROM orders
    GROUP BY customer_id
) AS summary
WHERE total_orders > 1;

-- find orders whose amount is greater than the average order amount of their customer.
SELECT *
FROM orders o1
WHERE amount > (
    SELECT AVG(o2.amount)
    FROM orders o2
    WHERE o2.customer_id = o1.customer_id
);

-- display each customer and their number of orders using a correlated subquery.
SELECT
    c.customer_id,
    c.customer_name,
    (
        SELECT COUNT(*)
        FROM orders o
        WHERE o.customer_id = c.customer_id
    ) AS total_orders
FROM customers c;

-- find customers who have placed at least one order using EXISTS.
SELECT *
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);

-- find customers who have never placed an order using NOT EXISTS.
SELECT *
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);

-- independent query
select 
	c.customer_id,
	c.customer_name,
	sum(o.amount) as total_spending
from customers c join orders o on c.customer_id = o.customer_id
group by c.customer_id, c.customer_name 
having sum(o.amount) > (
	select avg(customer_total) 
	from (
		select sum(o.amount) as customer_total from orders group by customer_id
	) as customer_totals
)
order by total_spending desc;


/* ================================================================
   PART 5 - CASE Statements and Conditional Logic
   ================================================================
*/

SELECT
    order_id,
    customer_id,
    amount,
    CASE
        WHEN amount >= 5000 THEN 'High Value'
        WHEN amount >= 2500 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS order_category
FROM orders
ORDER BY order_id;

-- classify every order as High, Medium or Low Value.
SELECT
    order_id,
    amount,
    CASE
        WHEN amount >= 5000 THEN 'High Value'
        WHEN amount >= 2500 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS order_category
FROM orders;

-- classify orders as Large or Small based on whether the amount is at least 4000.
SELECT
    order_id,
    amount,
    CASE
        WHEN amount >= 4000 THEN 'Large'
        ELSE 'Small'
    END AS order_size
FROM orders;

-- classify customers based on their city.
SELECT
    customer_name,
    city,
    CASE
        WHEN city IN ('Vadodara', 'Ahmedabad') THEN 'Gujarat'
        WHEN city IN ('Mumbai', 'Pune') THEN 'Maharashtra'
        ELSE 'Other'
    END AS state
FROM customers;

-- count the number of High, Medium and Low Value orders.
SELECT
    COUNT(CASE WHEN amount >= 5000 THEN 1 END) AS high_orders,
    COUNT(CASE WHEN amount >= 2500 AND amount < 5000 THEN 1 END) AS medium_orders,
    COUNT(CASE WHEN amount < 2500 THEN 1 END) AS low_orders
FROM orders;

-- calculate revenue from orders above and below 5000 separately.
SELECT
    SUM(CASE WHEN amount >= 5000 THEN amount ELSE 0 END) AS high_value_revenue,
    SUM(CASE WHEN amount < 5000 THEN amount ELSE 0 END) AS standard_revenue
FROM orders;

-- calculate the number of high-value orders placed by each customer.
SELECT
    customer_id,
    COUNT(CASE WHEN amount >= 5000 THEN 1 END) AS high_value_orders
FROM orders
GROUP BY customer_id;

-- display each customer's total spending and classify them as Premium or Regular.
SELECT
    c.customer_name,
    SUM(o.amount) AS total_spending,
    CASE
        WHEN SUM(o.amount) >= 10000 THEN 'Premium'
        ELSE 'Regular'
    END AS customer_category
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;

-- calculate the revenue generated by each order category.
SELECT
    CASE
        WHEN amount >= 5000 THEN 'High Value'
        WHEN amount >= 2500 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS category,
    SUM(amount) AS total_revenue
FROM orders
GROUP BY
    CASE
        WHEN amount >= 5000 THEN 'High Value'
        WHEN amount >= 2500 THEN 'Medium Value'
        ELSE 'Low Value'
    END;

-- display customers and classify them based on whether they have placed orders.
SELECT
    c.customer_name,
    CASE
        WHEN EXISTS (
            SELECT 1
            FROM orders o
            WHERE o.customer_id = c.customer_id
        ) THEN 'Active Customer'
        ELSE 'No Orders'
    END AS customer_status
FROM customers c;

-- display each order with a description based on its amount.
SELECT
    order_id,
    amount,
    CASE
        WHEN amount >= 6000 THEN 'Very High'
        WHEN amount >= 4000 THEN 'High'
        WHEN amount >= 2500 THEN 'Moderate'
        ELSE 'Low'
    END AS amount_description
FROM orders
ORDER BY amount DESC;

-- independent query
select 
	c.customer_name, c.city, count(o.order_id) as "Total Orders", 
	coalesce(sum(o.amount), 2) as "Total Spending",
	case
		when count(o.order_id) = 0 then 'Inactive'
		when coalesce(sum(o.amount), 0) >= 10000 then 'Premium'
		when coalesce(sum(o.amount), 0) >= 5000 then 'Regular'
		else 'Basic'
	end as "Customer Segment"
from customers c left join orders o on c.customer_id = o.customer_id 
group by c.customer_id, c.customer_name, c.city
order by "Total Spending" desc;


/* ================================================================
   PART 5 - NULL Handling
   ================================================================
*/

-- find all customers whose city is NULL.
SELECT * FROM customers WHERE city IS NULL;

-- find all customers whose city is NOT NULL.
SELECT * FROM customers WHERE city IS NOT NULL;

-- display customer names and cities.
-- replace missing cities with 'Unknown'.
SELECT customer_name, COALESCE(city, 'Unknown') AS city FROM customers;

-- display each customer's name and total spending. 
-- how 0 for customers who have not placed any orders.
SELECT c.customer_name, COALESCE(SUM(o.amount), 0) AS total_spend
FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name ORDER BY total_spend DESC;

-- count all orders and orders with a non-NULL amount.
SELECT COUNT(*) AS total_orders, COUNT(amount) AS orders_with_amount FROM orders;

-- calculate total revenue and average order value.
SELECT SUM(amount) AS total_revenue, AVG(amount) AS average_order_value FROM orders;

-- display customers and their order counts. Customers without orders should display 0.
SELECT c.customer_name, COUNT(o.order_id) AS order_count
FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name ORDER BY order_count DESC;

-- display all customers, sorting missing cities last.
SELECT * FROM customers ORDER BY city ASC NULLS LAST;

-- demonstrate how NULLIF prevents division by zero.
SELECT
    100.0 / NULLIF(0, 0) AS safe_division;

/* demonstrate the difference between ordinary NULL equality and PostgreSQL's 
	null-safe comparison. */
SELECT
    NULL = NULL AS ordinary_comparison,
    NULL IS NOT DISTINCT FROM NULL AS null_safe_comparison;


/* ================================================================
   PART 6(i)- String functions
   ================================================================
*/


-- display all customer names in uppercase.
SELECT UPPER(customer_name) AS uppercase_name FROM customers;

-- display all customer names in lowercase.
SELECT LOWER(customer_name) AS lowercase_name FROM customers;

-- display each customer name and its character length.
SELECT customer_name, LENGTH(customer_name) AS name_length FROM customers;

-- display customer names after removing leading and trailing spaces.
-- This demonstrates TRIM() on the existing values.
SELECT customer_name, TRIM(customer_name) AS cleaned_name FROM customers;

-- replace spaces in customer names with underscores.
SELECT customer_name, 
REPLACE(customer_name, ' ', '_') AS modified_name FROM customers;

-- combine customer name and city using CONCAT().
SELECT CONCAT(customer_name, ' - ', city) AS customer_details FROM customers;

-- extract the first five characters of every customer name.
SELECT customer_name, SUBSTRING(customer_name, 1, 5) AS extracted_text FROM customers;

-- find the position of the first space in each customer name.
SELECT customer_name, POSITION(' ' IN customer_name) AS space_position FROM customers;

-- extract the first and last names of customers using SPLIT_PART().
SELECT customer_name, SPLIT_PART(customer_name, ' ', 1) AS first_name,
SPLIT_PART(customer_name, ' ', 2) AS last_name FROM customers;

-- find customers whose names contain 'patel',
-- without considering uppercase or lowercase differences.
SELECT * FROM customers WHERE customer_name ILIKE '%patel%';

-- independent query
select customer_name, upper(customer_name), lower(customer_name), 
split_part(customer_name, ' ', 1) as first_name, 
split_part(customer_name, ' ', 2) as last_name, 
length(customer_name) as total_length from customers;


/* ================================================================
   PART 6(ii)- Date functions
   ================================================================
*/

-- display the current date.
SELECT CURRENT_DATE;

-- display the current timestamp.
SELECT CURRENT_TIMESTAMP;

-- display each order's year, month, and day separately.
SELECT
    order_id,
    order_date,
    EXTRACT(YEAR FROM order_date) AS order_year,
    EXTRACT(MONTH FROM order_date) AS order_month,
    EXTRACT(DAY FROM order_date) AS order_day
FROM orders;

-- display the month and total revenue for each month.
SELECT DATE_TRUNC('month', order_date) AS order_month, SUM(amount) AS monthly_revenue
FROM orders GROUP BY DATE_TRUNC('month', order_date) ORDER BY order_month;

-- display order dates in DD-MM-YYYY format.
SELECT order_id, TO_CHAR(order_date, 'DD-MM-YYYY') AS formatted_date FROM orders;

-- find orders placed between December 1 and December 3, 2026.
SELECT * FROM orders order_date BETWEEN DATE '2026-12-01' AND DATE '2026-12-03';

-- display each order date and the date seven days later.
SELECT order_id, order_date, order_date + 7 AS date_after_seven_days FROM orders;

-- calculate the age of each order in days.
SELECT order_id, order_date, CURRENT_DATE - order_date AS order_age_days FROM orders;

-- display the total number of orders and revenue for each day.
SELECT order_date, COUNT(*) AS total_orders, SUM(amount) AS daily_revenue
FROM orders GROUP BY order_date ORDER BY order_date;

-- display the quarter and total revenue for each quarter.
SELECT EXTRACT(YEAR FROM order_date) AS order_year, 
EXTRACT(QUARTER FROM order_date) AS order_quarter, SUM(amount) AS quarterly_revenue
FROM orders GROUP BY EXTRACT(YEAR FROM order_date), EXTRACT(QUARTER FROM order_date)
ORDER BY order_year, order_quarter;

-- independent query
select order_date, trim(to_char(order_date, 'Day')) as day_of_week,
count(order_id) as number_of_orders, round(sum(amount), 2) as total_daily_revenue,
round(avg(amount), 2) as average_order_value from orders group by order_date
order by order_date;








