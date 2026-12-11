/* ================================================================
   PART 1 - Common Table Expressions (CTEs)
   ================================================================
*/


/* Q1. Create a CTE named customer_sales that calculates 
the total spending of every customer. */
WITH customer_sales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
)
SELECT *
FROM customer_sales;


-- Q2. Find customers whose total spending exceeds 5000 using a CTE.
WITH customer_sales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
)
SELECT *
FROM customer_sales
WHERE total_spend > 5000;


-- Q3. Create a CTE that calculates the number of orders placed by each customer.
WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(*) AS total_orders
    FROM orders
    GROUP BY customer_id
)
SELECT *
FROM customer_orders;


-- Q4. Create a CTE that calculates the average order value for every customer.
WITH customer_average AS (
    SELECT
        customer_id,
        AVG(amount) AS average_order_value
    FROM orders
    GROUP BY customer_id
)
SELECT *
FROM customer_average;


-- Q5. Use a CTE and JOIN to display customer names alongside their total spending.
WITH customer_sales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
)
SELECT
    c.customer_name,
    cs.total_spend
FROM customers c
INNER JOIN customer_sales cs
    ON c.customer_id = cs.customer_id;


-- Q6. Use a CTE and LEFT JOIN to display every customer
-- including customers who have not placed orders.
WITH customer_sales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
)
SELECT
    c.customer_name,
    COALESCE(cs.total_spend, 0) AS total_spend
FROM customers c
LEFT JOIN customer_sales cs
    ON c.customer_id = cs.customer_id;


-- Q7. Find customers whose average order value is greater than 4000.
WITH customer_average AS (
    SELECT
        customer_id,
        AVG(amount) AS average_order_value
    FROM orders
    GROUP BY customer_id
)
SELECT *
FROM customer_average
WHERE average_order_value > 4000;


-- Q8. Create a customer sales report containing customer name, order count, 
-- total spending, and average order value.
WITH customer_sales AS (
    SELECT
        customer_id,
        COUNT(*) AS total_orders,
        SUM(amount) AS total_spend,
        AVG(amount) AS average_order_value
    FROM orders
    GROUP BY customer_id
)
SELECT
    c.customer_name,
    COALESCE(cs.total_orders, 0) AS total_orders,
    COALESCE(cs.total_spend, 0) AS total_spend,
    cs.average_order_value
FROM customers c
LEFT JOIN customer_sales cs
    ON c.customer_id = cs.customer_id
ORDER BY total_spend DESC;

-- independent query
with customer_sales as (
	select
		customer_id,
		count(*) as total_orders,
		sum(amount) as total_spending,
		avg(amount) as average_order_value
	from orders group by customer_id
) 
select 
		c.customer_name, 
		coalesce(cs.total_orders, 0) as total_orders, 
	   	coalesce(cs.total_spending, 0) as total_spend, 
	   	coalesce(cs.average_order_value, 0) as average_order_value
from customers c inner join customer_sales cs on c.customer_id = cs.customer_id
where cs.total_spending > 4000 and cs.total_orders > 2;


/* ================================================================
   PART 2 - Multiple Common Table Expressions
   ================================================================
*/

-- Q1. Create two CTEs. First calculate total spending per customer.
-- Then classify customers using CASE.
WITH
customer_sales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
),
customer_categories AS (
    SELECT
        customer_id,
        total_spend,
        CASE
            WHEN total_spend >= 10000 THEN 'Premium'
            WHEN total_spend >= 5000 THEN 'Regular'
            ELSE 'Basic'
        END AS category
    FROM customer_sales
)
SELECT *
FROM customer_categories;


-- Q2. Create one CTE for order counts and another for total revenue per customer.
-- Join the two CTEs in the final query.
WITH
order_counts AS (
    SELECT
        customer_id,
        COUNT(*) AS total_orders
    FROM orders
    GROUP BY customer_id
),
customer_revenue AS (
    SELECT
        customer_id,
        SUM(amount) AS total_revenue
    FROM orders
    GROUP BY customer_id
)
SELECT
    oc.customer_id,
    oc.total_orders,
    cr.total_revenue
FROM order_counts oc
INNER JOIN customer_revenue cr
    ON oc.customer_id = cr.customer_id;


-- Q3. Create a CTE to calculate customer spending. 
-- Create a second CTE to find customers spending more than 4000.
WITH
customer_sales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
),
high_value_customers AS (
    SELECT *
    FROM customer_sales
    WHERE total_spend > 4000
)
SELECT *
FROM high_value_customers;


-- Q4. Create three CTEs:
-- First: calculate order count per customer.
-- Second: calculate average order value per customer.
-- Third: combine both results.
WITH
order_counts AS (
    SELECT
        customer_id,
        COUNT(*) AS total_orders
    FROM orders
    GROUP BY customer_id
),
average_sales AS (
    SELECT
        customer_id,
        AVG(amount) AS average_order_value
    FROM orders
    GROUP BY customer_id
),
customer_metrics AS (
    SELECT
        oc.customer_id,
        oc.total_orders,
        av.average_order_value
    FROM order_counts oc
    INNER JOIN average_sales av
        ON oc.customer_id = av.customer_id
)
SELECT *
FROM customer_metrics;


-- Q5. Create a customer spending report using two CTEs.
-- Include every customer, including customers without orders.
WITH
customer_sales AS (
    SELECT
        customer_id,
        COUNT(*) AS total_orders,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
),
customer_report AS (
    SELECT
        c.customer_id,
        c.customer_name,
        COALESCE(cs.total_orders, 0) AS total_orders,
        COALESCE(cs.total_spend, 0) AS total_spend
    FROM customers c
    LEFT JOIN customer_sales cs
        ON c.customer_id = cs.customer_id
)
SELECT *
FROM customer_report
ORDER BY total_spend DESC;


-- Q6. Create two CTEs:
-- First calculate total revenue per customer.
-- Second classify customers into Premium, Regular and Basic.
-- Display customer names with their categories.
WITH
customer_sales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
),
customer_categories AS (
    SELECT
        customer_id,
        total_spend,
        CASE
            WHEN total_spend >= 10000 THEN 'Premium'
            WHEN total_spend >= 5000 THEN 'Regular'
            ELSE 'Basic'
        END AS category
    FROM customer_sales
)
SELECT
    c.customer_name,
    cc.total_spend,
    cc.category
FROM customers c
INNER JOIN customer_categories cc
    ON c.customer_id = cc.customer_id;


-- Q7. Create three CTEs to calculate:
-- Customer order count.
-- Customer total spending.
-- Customer average order value.
-- Combine the results and display customer names.
WITH
order_counts AS (
    SELECT customer_id, COUNT(*) AS total_orders
    FROM orders GROUP BY customer_id
),
total_sales AS (
    SELECT customer_id, SUM(amount) AS total_spend
    FROM orders GROUP BY customer_id
),
average_sales AS (
    SELECT customer_id, AVG(amount) AS average_order_value
    FROM orders GROUP BY customer_id
)
SELECT
    c.customer_name,
    oc.total_orders,
    ts.total_spend,
    av.average_order_value
FROM customers c
INNER JOIN order_counts oc
    ON c.customer_id = oc.customer_id
INNER JOIN total_sales ts
    ON c.customer_id = ts.customer_id
INNER JOIN average_sales av
    ON c.customer_id = av.customer_id
ORDER BY ts.total_spend DESC;


-- Q8. Create a customer report using multiple CTEs.
-- Include all customers, order counts, total spending,
-- average order value and spending category.
-- Customers without orders must be classified as Inactive.
WITH
customer_sales AS (
    SELECT
        customer_id,
        COUNT(*) AS total_orders,
        SUM(amount) AS total_spend,
        AVG(amount) AS average_order_value
    FROM orders
    GROUP BY customer_id
),
customer_metrics AS (
    SELECT
        c.customer_id,
        c.customer_name,
        COALESCE(cs.total_orders, 0) AS total_orders,
        COALESCE(cs.total_spend, 0) AS total_spend,
        cs.average_order_value
    FROM customers c
    LEFT JOIN customer_sales cs
        ON c.customer_id = cs.customer_id
),
customer_categories AS (
    SELECT
        *,
        CASE
            WHEN total_orders = 0 THEN 'Inactive'
            WHEN total_spend >= 10000 THEN 'Premium'
            WHEN total_spend >= 5000 THEN 'Regular'
            ELSE 'Basic'
        END AS customer_category
    FROM customer_metrics
)
SELECT *
FROM customer_categories
ORDER BY total_spend DESC;


-- independent query
with
order_counts as (
	select customer_id, count(*) as total_orders
	from orders group by customer_id
),
customer_revenue as (
	select customer_id, sum(amount) as total_spend, 
	avg(amount) as avg_order_value from orders group by customer_id 
),
customer_categories as (
	select customer_id, total_spend,
	case
		when total_spend = 0 then 'Inactive'
		when total_spend >= 10000 then 'Premium'
		when total_spend >= 4000 then 'Regular'
		else 'Basic'
	end as customer_category
	from customer_revenue
),
customer_performance_status as (
	select customer_id, total_orders,
	case
		when total_orders = 1 then 'First-time'
		when total_orders >= 2 then 'Occasional'
		when total_orders >= 3 then 'Frequent'
		else 'No purchase'
	end as customer_status
	from order_counts
)
select c.customer_name, oc.total_orders, cr.total_spend, cr.avg_order_value,
cc.customer_category, cps.customer_status 
from customers c left join order_counts oc on c.customer_id = oc.customer_id
left join customer_revenue cr on c.customer_id = cr.customer_id
left join customer_categories cc on c.customer_id = cc.customer_id
left join customer_performance_status cps on c.customer_id = cps.customer_id


/* ================================================================
   PART 3 - Window Function
   ================================================================
*/

-- Q1. Display every order along with the total revenue 
-- across all orders using a window function.
SELECT
    order_id,
    amount,
    SUM(amount) OVER () AS total_revenue
FROM orders;


-- Q2. Display every order along with the total spending
-- of the customer who placed it.
SELECT
    order_id,
    customer_id,
    amount,
    SUM(amount) OVER (
        PARTITION BY customer_id
    ) AS customer_total
FROM orders;


-- Q3. Calculate the average order value for each customer
-- without removing individual order records.
SELECT
    order_id,
    customer_id,
    amount,
    AVG(amount) OVER (
        PARTITION BY customer_id
    ) AS customer_average
FROM orders;


-- Q4. Count the number of orders placed by each customer using COUNT() OVER().
SELECT
    order_id,
    customer_id,
    COUNT(*) OVER (
        PARTITION BY customer_id
    ) AS total_orders
FROM orders;


-- Q5. Find the minimum and maximum order amount for every customer.
SELECT
    order_id,
    customer_id,
    amount,
    MIN(amount) OVER (
        PARTITION BY customer_id
    ) AS minimum_order,
    MAX(amount) OVER (
        PARTITION BY customer_id
    ) AS maximum_order
FROM orders;


-- Q6. Calculate the running revenue across all orders.
-- Sort by order date and then order ID.
SELECT
    order_id,
    order_date,
    amount,
    SUM(amount) OVER (
        ORDER BY order_date, order_id
    ) AS running_revenue
FROM orders;


-- Q7. Calculate cumulative spending separately for each customer.
SELECT
    order_id,
    customer_id,
    order_date,
    amount,
    SUM(amount) OVER (
        PARTITION BY customer_id
        ORDER BY order_date, order_id
    ) AS customer_running_spend
FROM orders;


-- Q8. Calculate daily revenue for each customer.
-- Partition the data by customer ID and order date.
SELECT
    order_id,
    customer_id,
    order_date,
    amount,
    SUM(amount) OVER (
        PARTITION BY customer_id, order_date
    ) AS daily_customer_revenue
FROM orders;


-- Q9. Display every order along with the overall
-- average order value and its customer's average order value.
SELECT
    order_id,
    customer_id,
    amount,
    AVG(amount) OVER () AS overall_average,
    AVG(amount) OVER (
        PARTITION BY customer_id
    ) AS customer_average
FROM orders;


-- Q10. Calculate each customer's total spending
-- and total order count while preserving individual orders.
SELECT
    order_id,
    customer_id,
    amount,
    SUM(amount) OVER (
        PARTITION BY customer_id
    ) AS customer_total_spend,
    COUNT(*) OVER (
        PARTITION BY customer_id
    ) AS customer_order_count
FROM orders;

-- independent query
select o.order_id, c.customer_name, o.order_date, o.amount, 
sum(o.amount) over (partition by c.customer_id) as customer_total_spending,
avg(o.amount) over (partition by c.customer_id) as customer_avg_order_value,
count(o.order_id) over (partition by c.customer_id) as customer_total_orders,
sum(o.amount) over () as overall_revenue
from orders o inner join customers c on o.customer_id = c.customer_id
order by c.customer_name, o.order_date;


/* ================================================================
   PART 4 - Ranking Functions
   ================================================================
*/

-- Q1. Assign a unique row number to every order,
-- starting with the highest order amount.
SELECT
    order_id,
    amount,
    ROW_NUMBER() OVER (
        ORDER BY amount DESC, order_id ASC
    ) AS row_num
FROM orders;


-- Q2. Rank all orders based on their amount using RANK().
SELECT
    order_id,
    amount,
    RANK() OVER (
        ORDER BY amount DESC
    ) AS sales_rank
FROM orders;


-- Q3. Rank all orders based on their amount using DENSE_RANK().
SELECT
    order_id,
    amount,
    DENSE_RANK() OVER (
        ORDER BY amount DESC
    ) AS sales_rank
FROM orders;


-- Q4. Assign a unique ranking to each customer's orders,
-- starting with their highest-value order.
SELECT
    order_id,
    customer_id,
    amount,
    ROW_NUMBER() OVER (
        PARTITION BY customer_id
        ORDER BY amount DESC, order_id ASC
    ) AS customer_order_rank
FROM orders;


-- Q5. Rank customers based on their total spending.
WITH customer_sales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
)
SELECT
    customer_id,
    total_spend,
    RANK() OVER (
        ORDER BY total_spend DESC
    ) AS customer_rank
FROM customer_sales;


-- Q6. Find the three highest-value orders.
WITH ranked_orders AS (
    SELECT
        order_id,
        customer_id,
        amount,
        ROW_NUMBER() OVER (
            ORDER BY amount DESC, order_id ASC
        ) AS row_num
    FROM orders
)
SELECT *
FROM ranked_orders
WHERE row_num <= 3;


-- Q7. Find the top two highest-value orders for every customer.
WITH ranked_orders AS (
    SELECT
        order_id,
        customer_id,
        amount,
        ROW_NUMBER() OVER (
            PARTITION BY customer_id
            ORDER BY amount DESC, order_id ASC
        ) AS row_num
    FROM orders
)
SELECT *
FROM ranked_orders
WHERE row_num <= 2
ORDER BY customer_id, row_num;


-- Q8. Rank customers based on their average order value.
WITH customer_average AS (
    SELECT
        customer_id,
        AVG(amount) AS average_order_value
    FROM orders
    GROUP BY customer_id
)
SELECT
    customer_id,
    average_order_value,
    DENSE_RANK() OVER (
        ORDER BY average_order_value DESC
    ) AS average_value_rank
FROM customer_average;


-- Q9. Find all orders belonging to the top three distinct order amount levels.
WITH ranked_orders AS (
    SELECT
        order_id,
        amount,
        DENSE_RANK() OVER (
            ORDER BY amount DESC
        ) AS amount_rank
    FROM orders
)
SELECT *
FROM ranked_orders
WHERE amount_rank <= 3;


-- Q10. Display customer names, total spending, and their spending rank.
WITH customer_sales AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spend
    FROM orders
    GROUP BY customer_id
)
SELECT
    c.customer_name,
    cs.total_spend,
    DENSE_RANK() OVER (
        ORDER BY cs.total_spend DESC
    ) AS customer_rank
FROM customers c
INNER JOIN customer_sales cs
    ON c.customer_id = cs.customer_id
ORDER BY customer_rank;

-- independent query
with customer_metrics as (
	select
		c.customer_id,
		c.customer_name,
		count(o.order_id) as total_orders,
		sum(o.amount) as total_spending,
		avg(o.amount) as avg_order_value
	from customers c inner join orders o on c.customer_id = o.customer_id
	group by c.customer_id, c.customer_name
)
select 
	customer_name, 
	total_orders, 
	total_spending, 
	round(avg_order_value, 2) as avg_order_value,
	row_number() over (order by total_spending desc) as unique_row_number,
	rank() over (order by total_spending desc) as competition_rank,
	dense_rank() over (order by total_spending desc) as dense_rank
from customer_metrics order by total_spending desc;

/* ================================================================
   PART 5 - LAG() & LEAD()
   ================================================================
*/

-- Q1. Display every order with the previous order amount using LAG().
SELECT
    order_id,
    order_date,
    amount,
    LAG(amount) OVER (
        ORDER BY order_date, order_id
    ) AS previous_amount
FROM orders;


-- Q2. Display every order with the next order amount using LEAD().
SELECT
    order_id,
    order_date,
    amount,
    LEAD(amount) OVER (
        ORDER BY order_date, order_id
    ) AS next_amount
FROM orders;


-- Q3. Retrieve the amount of the order placed two rows before the current order.
SELECT
    order_id,
    amount,
    LAG(amount, 2) OVER (
        ORDER BY order_date, order_id
    ) AS amount_two_rows_before
FROM orders;


-- Q4. Retrieve the amount of the order placed two rows after the current order.
SELECT
    order_id,
    amount,
    LEAD(amount, 2) OVER (
        ORDER BY order_date, order_id
    ) AS amount_two_rows_after
FROM orders;


-- Q5. Calculate the difference between 
-- the current order amount and the previous order amount.
SELECT
    order_id,
    amount,
    LAG(amount) OVER (
        ORDER BY order_date, order_id
    ) AS previous_amount,
    amount - LAG(amount) OVER (
        ORDER BY order_date, order_id
    ) AS amount_difference
FROM orders;


-- Q6. Compare each customer's current order with their previous order.
SELECT
    order_id,
    customer_id,
    order_date,
    amount,
    LAG(amount) OVER (
        PARTITION BY customer_id
        ORDER BY order_date, order_id
    ) AS previous_customer_order
FROM orders;


-- Q7. Calculate the percentage change between consecutive orders 
-- across the entire dataset.
SELECT
    order_id,
    amount,
    LAG(amount) OVER (
        ORDER BY order_date, order_id
    ) AS previous_amount,
    ROUND(
        (
            amount - LAG(amount) OVER (
                ORDER BY order_date, order_id
            )
        ) * 100.0
        / NULLIF(
            LAG(amount) OVER (
                ORDER BY order_date, order_id
            ),
            0
        ),
        2
    ) AS percentage_change
FROM orders;


-- Q8. Display the previous and next order amount for every customer separately.
SELECT
    order_id,
    customer_id,
    amount,
    LAG(amount) OVER (
        PARTITION BY customer_id
        ORDER BY order_date, order_id
    ) AS previous_amount,
    LEAD(amount) OVER (
        PARTITION BY customer_id
        ORDER BY order_date, order_id
    ) AS next_amount
FROM orders;


-- Q9. Identify orders where the current order amount
-- is greater than the previous order amount placed by the same customer.
WITH order_comparison AS (
    SELECT
        order_id,
        customer_id,
        amount,
        LAG(amount) OVER (
            PARTITION BY customer_id
            ORDER BY order_date, order_id
        ) AS previous_amount
    FROM orders
)
SELECT *
FROM order_comparison
WHERE amount > previous_amount;


-- Q10. Build an order comparison report containing
-- current amount, previous amount, next amount, 
-- and difference from the previous order.
WITH order_comparison AS (
    SELECT
        order_id,
        customer_id,
        order_date,
        amount,

        LAG(amount) OVER (
            PARTITION BY customer_id
            ORDER BY order_date, order_id
        ) AS previous_amount,

        LEAD(amount) OVER (
            PARTITION BY customer_id
            ORDER BY order_date, order_id
        ) AS next_amount

    FROM orders
)
SELECT
    *,
    amount - previous_amount AS amount_difference
FROM order_comparison
ORDER BY customer_id, order_date, order_id;

-- independent query
select 
	c.customer_name,
	o.order_id, 
	o.order_date,
	o.amount as current_amount,
	lag(o.amount) over (
		partition by c.customer_id order by o.order_date, o.order_id
	) as previous_order_amount,
	lead(o.amount) over (
		partition by c.customer_id order by o.order_date, o.order_id
	) as next_order_amount,
	o.amount - lag(o.amount) over (
		partition by c.customer_id order by o.order_date, o.order_id
	) as difference_from_previous_order,
	round(
		(
			(
				o.amount - lag(o.amount) over (
					partition by c.customer_id
					order by o.order_date, o.order_id
				)
			) * 100
		) / nullif(
			lag(o.amount) over (
				partition by c.customer_id order by o.order_date, o.order_id
			), 0
		), 
		2
	) as percentage_change_from_previous_order
from customers c inner join orders o on c.customer_id = o.customer_id
order by c.customer_name, o.order_date, o.order_id


/* ================================================================
   PART 6 - Running Totals and Moving Averages
   ================================================================
*/

-- Q1. Calculate the running total of revenue across all orders.
SELECT
    order_id,
    order_date,
    amount,
    SUM(amount) OVER (
        ORDER BY order_date, order_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total
FROM orders
ORDER BY order_date, order_id;

-- Q2. Calculate the running total of revenue separately for each customer.
SELECT
    customer_id,
    order_id,
    order_date,
    amount,
    SUM(amount) OVER (
        PARTITION BY customer_id
        ORDER BY order_date, order_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS customer_running_total
FROM orders
ORDER BY customer_id, order_date, order_id;

-- Q3. Calculate a 3-row moving average of order amounts.
SELECT
    order_id,
    order_date,
    amount,
    ROUND(
        AVG(amount) OVER (
            ORDER BY order_date, order_id
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ),
        2
    ) AS moving_average
FROM orders
ORDER BY order_date, order_id;

-- Q4. Calculate a 2-row moving average separately for each customer.
SELECT
    customer_id,
    order_id,
    order_date,
    amount,
    ROUND(
        AVG(amount) OVER (
            PARTITION BY customer_id
            ORDER BY order_date, order_id
            ROWS BETWEEN 1 PRECEDING AND CURRENT ROW
        ),
        2
    ) AS customer_moving_average
FROM orders
ORDER BY customer_id, order_date, order_id;

-- Q5. Display each order's amount, running total, 
-- and moving average in the same query.
SELECT
    order_id,
    order_date,
    amount,
    SUM(amount) OVER (
        ORDER BY order_date, order_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total,
    ROUND(
        AVG(amount) OVER (
            ORDER BY order_date, order_id
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ),
        2
    ) AS moving_average
FROM orders
ORDER BY order_date, order_id;

-- Q6. Display orders where the running total exceeds ₹15,000.
WITH revenue_tracker AS (
    SELECT
        order_id,
        order_date,
        amount,
        SUM(amount) OVER (
            ORDER BY order_date, order_id
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS running_total
    FROM orders
)
SELECT *
FROM revenue_tracker
WHERE running_total > 15000
ORDER BY order_date, order_id;

-- Q7. Calculate each customer's running total and display their name.
SELECT
    c.customer_name,
    o.order_id,
    o.order_date,
    o.amount,
    SUM(o.amount) OVER (
        PARTITION BY o.customer_id
        ORDER BY o.order_date, o.order_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS customer_running_total
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
ORDER BY c.customer_name, o.order_date, o.order_id;

-- Q8. Calculate a 3-row moving average rounded to two decimal places.
SELECT
    order_id,
    order_date,
    amount,
    ROUND(
        AVG(amount) OVER (
            ORDER BY order_date, order_id
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ),
        2
    ) AS three_row_moving_average
FROM orders
ORDER BY order_date, order_id;

-- Q9. Calculate each customer's cumulative revenue 
-- and compare it with their final total revenue.
SELECT
    customer_id,
    order_id,
    order_date,
    amount,
    SUM(amount) OVER (
        PARTITION BY customer_id
        ORDER BY order_date, order_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_revenue,
    SUM(amount) OVER (
        PARTITION BY customer_id
    ) AS final_customer_revenue
FROM orders
ORDER BY customer_id, order_date, order_id;

-- Q10. Create a customer-wise sales report with running totals 
-- and 2-order moving averages.
SELECT
    c.customer_name,
    o.order_id,
    o.order_date,
    o.amount,
    SUM(o.amount) OVER (
        PARTITION BY o.customer_id
        ORDER BY o.order_date, o.order_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS customer_running_total,
    ROUND(
        AVG(o.amount) OVER (
            PARTITION BY o.customer_id
            ORDER BY o.order_date, o.order_id
            ROWS BETWEEN 1 PRECEDING AND CURRENT ROW
        ),
        2
    ) AS customer_moving_average
FROM orders o
INNER JOIN customers c
    ON o.customer_id = c.customer_id
ORDER BY c.customer_name, o.order_date, o.order_id;

-- independent query
select 
	c.customer_name,
	o.order_id,
	o.order_date,
	o.amount,
	sum(o.amount) over (
		order by o.order_date, o.order_id
		rows between unbounded preceding and current row
	) as overall_running_revenue,
	sum(o.amount) over (
		partition by o.customer_id
		order by o.order_date, o.order_id
		rows between unbounded preceding and current row		
	) as customer_running_revenue,
	round(
		avg(o.amount) over (
			order by o.order_date, o.order_id
			rows between 2 preceding and current row
		), 2
	) as overall_moving_avg,
	round(
		avg(o.amount) over (
			partition by o.customer_id
			order by o.order_date, o.order_id
			rows between 2 preceding and current row
		), 2
	) as customer_moving_avg
from orders o inner join customers c on o.customer_id = c.customer_id
order by o.order_date, o.order_id;


/* ================================================================
   PART 7 - VIEWS 
   ================================================================
*/

-- Q1. Create a view containing customer name, city, order ID, order date, and amount.
CREATE OR REPLACE VIEW customer_order_details AS
SELECT
    c.customer_name,
    c.city,
    o.order_id,
    o.order_date,
    o.amount
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

-- Q2. Retrieve all records from customer_order_details.
SELECT *
FROM customer_order_details;

-- Q3. Display orders whose amount is greater than ₹4,000.
SELECT *
FROM customer_order_details
WHERE amount > 4000
ORDER BY amount DESC;

-- Q4. Create a customer revenue report including customers with no orders.
CREATE OR REPLACE VIEW customer_revenue_report AS
SELECT
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) AS total_orders,
    COALESCE(SUM(o.amount), 0) AS total_revenue,
    COALESCE(ROUND(AVG(o.amount), 2), 0) AS average_order_value
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.customer_name;

-- Q5. Retrieve the top three customers based on total revenue.
SELECT
    customer_name,
    total_orders,
    total_revenue,
    average_order_value
FROM customer_revenue_report
ORDER BY total_revenue DESC
LIMIT 3;

-- Q6. Replace customer_revenue_report and include the customer's city.
CREATE OR REPLACE VIEW customer_revenue_report AS
SELECT
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) AS total_orders,
    COALESCE(SUM(o.amount), 0) AS total_revenue,
    COALESCE(ROUND(AVG(o.amount), 2), 0) AS average_order_value,
	c.city
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.customer_name,
    c.city;

SELECT *
FROM customer_revenue_report;

-- Q7. Create a view displaying customers whose total revenue exceeds ₹5,000.
CREATE OR REPLACE VIEW high_value_customers AS
SELECT
    customer_name,
    city,
    total_revenue
FROM customer_revenue_report
WHERE total_revenue > 5000;

SELECT *
FROM high_value_customers
ORDER BY total_revenue DESC;

-- Q8. Create a materialized view storing each customer's total order count.
CREATE MATERIALIZED VIEW customer_order_count AS
SELECT
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) AS total_orders
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.customer_name;

SELECT *
FROM customer_order_count
ORDER BY customer_id;

-- Q9. Compare normal and materialized views after inserting a new order.
BEGIN;

-- Insert a temporary order for Rahul Sharma (customer_id = 1).
INSERT INTO orders (customer_id, order_date, amount)
VALUES (1, '2026-12-05', 4000);

-- Check the normal view: it should reflect the new order immediately.
SELECT *
FROM customer_revenue_report
WHERE customer_id = 1;

-- Check the materialized view: it still contains the old result.
SELECT *
FROM customer_order_count
WHERE customer_id = 1;

-- Refresh the materialized view.
REFRESH MATERIALIZED VIEW customer_order_count;

-- Check the materialized view again: it should now show the updated count.
SELECT *
FROM customer_order_count
WHERE customer_id = 1;

-- Undo the temporary insertion.
ROLLBACK;

-- Restore the materialized view after rolling back the test transaction.
REFRESH MATERIALIZED VIEW customer_order_count;

-- Q10. Drop the views and materialized view created in this exercise.

DROP VIEW IF EXISTS high_value_customers;

DROP VIEW IF EXISTS customer_revenue_report;

DROP VIEW IF EXISTS customer_order_details;

DROP MATERIALIZED VIEW IF EXISTS customer_order_count;

-- independent query
CREATE OR REPLACE VIEW customer_performance AS
SELECT
    c.customer_name,
    c.city,
    COUNT(o.order_id) AS total_orders,
    COALESCE(SUM(o.amount), 0) AS total_revenue,
    COALESCE(ROUND(AVG(o.amount), 2), 0) AS average_order_value
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name, c.city;

CREATE OR REPLACE VIEW high_value_customers AS
SELECT
    customer_name,
    city,
    total_revenue
FROM customer_performance
WHERE total_revenue > 5000;

CREATE OR REPLACE VIEW customer_purchase_history AS
SELECT
    c.customer_name,
    o.order_id,
    o.order_date,
    o.amount AS order_amount
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

SELECT * FROM customer_performance;

SELECT * FROM high_value_customers;

SELECT * FROM customer_purchase_history;

/* ================================================================
   PART 8 - UNION & UNION ALL
   ================================================================
*/

-- Create a table for archived customer records.
CREATE TABLE archived_customers (
    customer_id INTEGER,
    customer_name VARCHAR(100),
    city VARCHAR(50)
);

-- Insert archived customer records.
INSERT INTO archived_customers(customer_id, customer_name, city)
VALUES (101, 'Aarav Desai', 'Surat'),
(102, 'Meera Joshi', 'Ahmedabad'),
(103, 'Rahul Sharma', 'Vadodara');

-- Combine current and archived customer records without duplicates.
SELECT customer_id, customer_name, city FROM customers
UNION
SELECT customer_id, customer_name, city FROM archived_customers;

-- Combine current and archived customer records while retaining duplicates.
SELECT customer_id, customer_name, city FROM customers
UNION ALL
SELECT customer_id, customer_name, city FROM archived_customers;

-- Q1. Retrieve all unique cities from the customers table using UNION.
SELECT city FROM customers WHERE city IS NOT NULL
UNION
SELECT city FROM customers WHERE city IS NOT NULL
ORDER BY city;

-- Q2. Retrieve cities using UNION ALL and observe duplicate records.
SELECT city FROM customers WHERE city IS NOT NULL
UNION ALL
SELECT city FROM customers WHERE city IS NOT NULL
ORDER BY city;

-- Q3. Combine customer names and cities into one column named information.
SELECT customer_name AS information FROM customers
UNION
SELECT city AS information FROM customers
ORDER BY information;

-- Q4. Create new_customers table and insert three sample records.
CREATE TABLE IF NOT EXISTS new_customers (
    customer_id INTEGER,
    customer_name VARCHAR(100),
    city VARCHAR(50)
);
INSERT INTO new_customers (customer_id, customer_name, city)
VALUES (201, 'Aarav Shah', 'Vadodara'),
(202, 'Diya Patel', 'Surat'),
(203, 'Krish Mehta', 'Ahmedabad');

-- Q5. Combine current and new customer records using UNION.
SELECT customer_id, customer_name, city FROM customers
UNION
SELECT customer_id, customer_name, city FROM new_customers
ORDER BY customer_id;

-- Q6. Combine current and new customer records using UNION ALL.
SELECT customer_id, customer_name, city FROM customers
UNION ALL
SELECT customer_id, customer_name, city FROM new_customers
ORDER BY customer_id;

-- Q7. Retrieve customers from Vadodara and Ahmedabad using UNION.
SELECT customer_name, city FROM customers WHERE city = 'Vadodara'
UNION
SELECT customer_name, city FROM customers WHERE city = 'Ahmedabad'
ORDER BY customer_name;
-- OR
select customer_name, city from customers 
where city = 'Vadodara' or city = 'Ahmedabad' order by customer_name;

-- Q8. Combine current and new customer counts using UNION ALL.
SELECT 'Current Customers' AS customer_type, COUNT(*) AS total_customers
FROM customers
UNION ALL
SELECT 'New Customers' AS customer_type, COUNT(*) AS total_customers
FROM new_customers;

-- Q9. Combine customer names and cities while removing duplicate combinations.
SELECT customer_name, city FROM customers
UNION
SELECT customer_name, city FROM new_customers
ORDER BY customer_name;

-- Q10. Consolidate current, archived, and new customer records using UNION ALL.
SELECT customer_id, customer_name, city, 'Current' AS source_type FROM customers
UNION ALL
SELECT customer_id, customer_name, city, 'Archived' AS source_type 
FROM archived_customers
UNION ALL
SELECT customer_id, customer_name, city, 'New' AS source_type FROM new_customers
ORDER BY customer_name;

-- Consolidate customer records while removing completely identical rows.

SELECT customer_id, customer_name, city FROM customers
UNION
SELECT customer_id, customer_name, city FROM archived_customers
UNION
SELECT customer_id, customer_name, city FROM new_customers
ORDER BY customer_name;


/* ================================================================
   PART 9 - Indexing and Query Optimization Fundamentals
   ================================================================
*/

-- Q1. Create an index on the city column of the customers table.
CREATE INDEX IF NOT EXISTS idx_customers_city
ON customers(city);


-- Q2. Create an index on the order_date column of the orders table.
CREATE INDEX IF NOT EXISTS idx_orders_order_date
ON orders(order_date);


-- Q3. Use EXPLAIN to examine a query that searches for customers from Vadodara.
EXPLAIN
SELECT *
FROM customers
WHERE city = 'Vadodara';


-- Q4. Use EXPLAIN ANALYZE to examine orders where the amount is greater than 3000.
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE amount > 3000;


-- Q5. Create a composite index on customer_id and order_date in the orders table.
CREATE INDEX IF NOT EXISTS idx_orders_customer_date
ON orders(customer_id, order_date);


-- Q6. Use EXPLAIN ANALYZE to examine orders belonging to customer ID 1.
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 1;


-- Q7. Rewrite a query using EXTRACT(YEAR...) to filter orders from 2026 using a date range.
SELECT *
FROM orders
WHERE order_date >= DATE '2026-01-01'
  AND order_date < DATE '2027-01-01';


-- Q8. Find customers who have placed at least one order using EXISTS.
SELECT
    c.customer_id,
    c.customer_name,
    c.city
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);


-- Q9. Compare SELECT * with selecting only required columns using EXPLAIN ANALYZE.

-- Query 1: Retrieve all columns.
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 1;

-- Query 2: Retrieve only the required columns.
EXPLAIN ANALYZE
SELECT order_id, order_date, amount
FROM orders
WHERE customer_id = 1;


-- Q10. Remove the indexes created in Q1, Q2 and Q5.
DROP INDEX IF EXISTS idx_customers_city;

DROP INDEX IF EXISTS idx_orders_order_date;

DROP INDEX IF EXISTS idx_orders_customer_date;

-- independent query
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 1;

CREATE INDEX idx_orders_customer_id
ON orders (customer_id);

ANALYZE orders;

EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 1;

DROP INDEX IF EXISTS idx_orders_customer_id;








