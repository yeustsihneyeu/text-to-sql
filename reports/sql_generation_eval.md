# SQL Generation Evaluation Report

Dataset size: 20 questions

## Summary

| model | parse_rate | execution_rate | result_set_accuracy | avg_generation_latency_seconds |
| --- | ---: | ---: | ---: | ---: |
| qwen2.5-coder:7b | 1.000 | 0.850 | 0.550 | 6.156 |
| mannix/defog-llama3-sqlcoder-8b:latest | 1.000 | 0.850 | 0.750 | 4.611 |
| HridaAI/hrida-t2sql:latest | 0.950 | 0.700 | 0.500 | 2.894 |
| gpt-4.1 | 0.950 | 0.950 | 0.800 | 2.062 |

## Model: qwen2.5-coder:7b


### easy_01 - How many customers do we have in total?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 4.579

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
```

#### sql
```sql
SELECT COUNT(*) AS total_customers FROM customers;
```

#### gold_result
```text
status: ok
columns: ['customer_count']
row_count: 1
rows: [(99441,)]
```

#### result
```text
status: ok
columns: ['total_customers']
row_count: 1
rows: [(99441,)]
```

### easy_02 - How many customers are there in each state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 5.339

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
```

#### sql
```sql
SELECT customer_state, COUNT(*) AS num_customers FROM customers GROUP BY customer_state ORDER BY num_customers DESC
```

#### gold_result
```text
status: ok
columns: ['customer_state', 'customer_count']
row_count: 5
rows: [('SP', 41746), ('RJ', 12852), ('MG', 11635), ('RS', 5466), ('PR', 5045)]
```

#### result
```text
status: ok
columns: ['customer_state', 'num_customers']
row_count: 5
rows: [('SP', 41746), ('RJ', 12852), ('MG', 11635), ('RS', 5466), ('PR', 5045)]
```

### easy_03 - Can you break down orders by status?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 4.648

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
```

#### sql
```sql
SELECT order_status, COUNT(order_id) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC
```

#### gold_result
```text
status: ok
columns: ['order_status', 'order_count']
row_count: 5
rows: [('delivered', 96478), ('shipped', 1107), ('canceled', 625), ('unavailable', 609), ('invoiced', 314)]
```

#### result
```text
status: ok
columns: ['order_status', 'order_count']
row_count: 5
rows: [('delivered', 96478), ('shipped', 1107), ('canceled', 625), ('unavailable', 609), ('invoiced', 314)]
```

### easy_04 - How many delivered orders were placed in 2018?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 5.750

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
```

#### sql
```sql
SELECT COUNT(order_id) AS delivered_orders FROM orders WHERE YEAR(order_delivered_customer_date) = 2018 AND order_status = 'delivered';
```

#### gold_result
```text
status: ok
columns: ['delivered_orders_2018']
row_count: 1
rows: [(52783,)]
```

#### result
```text
status: error
error: no such function: YEAR
```

### easy_05 - What's the average payment amount for each payment type?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 6.161

#### gold_sql
```sql
SELECT payment_type, AVG(payment_value) AS avg_payment_value FROM order_payments GROUP BY payment_type ORDER BY avg_payment_value DESC;
```

#### sql
```sql
SELECT payment_type, AVG(payment_value) AS average_payment FROM order_payments GROUP BY payment_type ORDER BY average_payment DESC
```

#### gold_result
```text
status: ok
columns: ['payment_type', 'avg_payment_value']
row_count: 5
rows: [('credit_card', 163.31902064), ('boleto', 145.0344354), ('debit_card', 142.57017005), ('voucher', 65.70335411), ('not_defined', 0.0)]
```

#### result
```text
status: ok
columns: ['payment_type', 'average_payment']
row_count: 5
rows: [('credit_card', 163.31902064), ('boleto', 145.0344354), ('debit_card', 142.57017005), ('voucher', 65.70335411), ('not_defined', 0.0)]
```

### easy_06 - Show me the 5 most expensive order items.

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 4.783

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
```

#### sql
```sql
SELECT product_id, price FROM order_items ORDER BY price DESC LIMIT 5
```

#### gold_result
```text
status: ok
columns: ['order_id', 'order_item_id', 'product_id', 'price']
row_count: 5
rows: [('0812eb902a67711a1cb742b3cdaa65ae', 1, '489ae2aa008f021502940f251d4cce7f', 6735.0), ('fefacc66af859508bf1a7934eab1e97f', 1, '69c590f7ffc7bf8db97190b6cb6ed62e', 6729.0), ('f5136e38d1a14a4dbd87dff67da82701', 1, '1bdf5e6731585cf01aa8169c7028d6ad', 6499.0), ('a96610ab360d42a2e5335a3998b4718a', 1, 'a6492cc69376c469ab6f61d8f44de961', 4799.0), ('199af31afc78c699f0dbf71fb178d4d4', 1, 'c3ed642d592594bb648ff4a04cee2747', 4690.0)]
```

#### result
```text
status: ok
columns: ['product_id', 'price']
row_count: 5
rows: [('489ae2aa008f021502940f251d4cce7f', 6735.0), ('69c590f7ffc7bf8db97190b6cb6ed62e', 6729.0), ('1bdf5e6731585cf01aa8169c7028d6ad', 6499.0), ('a6492cc69376c469ab6f61d8f44de961', 4799.0), ('c3ed642d592594bb648ff4a04cee2747', 4690.0)]
```

### easy_07 - What's the average review score overall?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 3.710

#### gold_sql
```sql
SELECT AVG(review_score) AS avg_review_score FROM order_reviews;
```

#### sql
```sql
SELECT AVG(review_score) AS average_review_score FROM order_reviews
```

#### gold_result
```text
status: ok
columns: ['avg_review_score']
row_count: 1
rows: [(4.08642062,)]
```

#### result
```text
status: ok
columns: ['average_review_score']
row_count: 1
rows: [(4.08642062,)]
```

### easy_08 - How many 1-star reviews do we have?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 4.889

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
```

#### sql
```sql
SELECT COUNT(*) AS total_1_star_reviews FROM order_reviews WHERE review_score = 1;
```

#### gold_result
```text
status: ok
columns: ['one_star_review_count']
row_count: 1
rows: [(11424,)]
```

#### result
```text
status: ok
columns: ['total_1_star_reviews']
row_count: 1
rows: [(11424,)]
```

### easy_09 - How many sellers are there in each state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 7.703

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
```

#### sql
```sql
SELECT seller_state, COUNT(seller_id) AS number_of_sellers FROM sellers GROUP BY seller_state ORDER BY number_of_sellers DESC;
```

#### gold_result
```text
status: ok
columns: ['seller_state', 'seller_count']
row_count: 5
rows: [('SP', 1849), ('PR', 349), ('MG', 244), ('SC', 190), ('RJ', 171)]
```

#### result
```text
status: ok
columns: ['seller_state', 'number_of_sellers']
row_count: 5
rows: [('SP', 1849), ('PR', 349), ('MG', 244), ('SC', 190), ('RJ', 171)]
```

### easy_10 - How many products are missing a category?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 4.796

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
```

#### sql
```sql
SELECT COUNT(*) FROM products WHERE product_category_name IS NULL OR product_category_name = ''
```

#### gold_result
```text
status: ok
columns: ['uncategorized_product_count']
row_count: 1
rows: [(610,)]
```

#### result
```text
status: ok
columns: ['COUNT(*)']
row_count: 1
rows: [(610,)]
```

### easy_11 - How many qualified leads did we get each month in 2018?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 7.485

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
```

#### sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS month, COUNT(*) AS qualified_leads FROM leads_qualified WHERE strftime('%Y', first_contact_date) = '2018' GROUP BY month ORDER BY month ASC;
```

#### gold_result
```text
status: ok
columns: ['contact_month', 'lead_count']
row_count: 5
rows: [('2018-01', 1141), ('2018-02', 1028), ('2018-03', 1174), ('2018-04', 1352), ('2018-05', 1303)]
```

#### result
```text
status: ok
columns: ['month', 'qualified_leads']
row_count: 5
rows: [('2018-01', 1141), ('2018-02', 1028), ('2018-03', 1174), ('2018-04', 1352), ('2018-05', 1303)]
```

### easy_12 - How many closed leads are in each business segment?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 7.706

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
```

#### sql
```sql
SELECT business_segment, COUNT(*) AS closed_leads_count FROM leads_closed WHERE lead_type = 'closed' GROUP BY business_segment ORDER BY closed_leads_count DESC;
```

#### gold_result
```text
status: ok
columns: ['business_segment', 'closed_lead_count']
row_count: 5
rows: [('home_decor', 105), ('health_beauty', 93), ('car_accessories', 77), ('household_utilities', 71), ('construction_tools_house_garden', 69)]
```

#### result
```text
status: ok
columns: ['business_segment', 'closed_leads_count']
row_count: 0
rows: []
```

### easy_13 - How many orders came from customers in Sao Paulo?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 7.354

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
```

#### sql
```sql
SELECT COUNT(o.order_id) AS num_orders FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE c.customer_city = 'São Paulo'
```

#### gold_result
```text
status: ok
columns: ['order_count']
row_count: 1
rows: [(15540,)]
```

#### result
```text
status: ok
columns: ['num_orders']
row_count: 1
rows: [(0,)]
```

### easy_14 - What's the total payment amount for canceled orders?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 7.219

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
```

#### sql
```sql
SELECT SUM(order_payments.payment_value) AS total_payment_amount FROM orders JOIN order_payments ON orders.order_id = order_payments.order_id WHERE orders.order_status = 'Canceled';
```

#### gold_result
```text
status: ok
columns: ['total_canceled_payment_value']
row_count: 1
rows: [(143255.6,)]
```

#### result
```text
status: ok
columns: ['total_payment_amount']
row_count: 1
rows: [(None,)]
```

### easy_15 - What are the top 10 seller cities by seller count?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 5.465

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
```

#### sql
```sql
SELECT seller_city, COUNT(seller_id) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10
```

#### gold_result
```text
status: ok
columns: ['seller_city', 'seller_count']
row_count: 5
rows: [('sao paulo', 694), ('curitiba', 127), ('rio de janeiro', 96), ('belo horizonte', 68), ('ribeirao preto', 52)]
```

#### result
```text
status: ok
columns: ['seller_city', 'seller_count']
row_count: 5
rows: [('sao paulo', 694), ('curitiba', 127), ('rio de janeiro', 96), ('belo horizonte', 68), ('ribeirao preto', 52)]
```

### easy_16 - What's the average freight cost by seller state?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 8.371

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
```

#### sql
```sql
SELECT AVG(freight_value) AS average_freight_cost, seller_state FROM order_items JOIN sellers ON order_items.seller_id = sellers.seller_id GROUP BY seller_state ORDER BY average_freight_cost DESC
```

#### gold_result
```text
status: ok
columns: ['seller_state', 'avg_freight_value']
row_count: 5
rows: [('RO', 50.91285714), ('CE', 46.38117021), ('PB', 39.18815789), ('PI', 36.94333333), ('AC', 32.84)]
```

#### result
```text
status: ok
columns: ['average_freight_cost', 'seller_state']
row_count: 5
rows: [(50.91285714, 'RO'), (46.38117021, 'CE'), (39.18815789, 'PB'), (36.94333333, 'PI'), (32.84, 'AC')]
```

### easy_17 - Which English product categories have the most products?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 9.224

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
```

#### sql
```sql
SELECT p.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation t ON p.product_category_name = t.product_category_name GROUP BY p.product_category_name_english ORDER BY product_count DESC LIMIT 1
```

#### gold_result
```text
status: ok
columns: ['product_category_name_english', 'product_count']
row_count: 5
rows: [('bed_bath_table', 3029), ('sports_leisure', 2867), ('furniture_decor', 2657), ('health_beauty', 2444), ('housewares', 2335)]
```

#### result
```text
status: error
error: no such column: p.product_category_name_english
```

### easy_18 - How many orders used voucher payments?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 4.425

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
```

#### sql
```sql
SELECT COUNT(order_id) AS number_of_orders FROM order_payments WHERE payment_type = 'voucher';
```

#### gold_result
```text
status: ok
columns: ['voucher_order_count']
row_count: 1
rows: [(3866,)]
```

#### result
```text
status: ok
columns: ['number_of_orders']
row_count: 1
rows: [(5775,)]
```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 6.284

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
```

#### sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_revenue FROM leads_closed WHERE has_company = 1
```

#### gold_result
```text
status: ok
columns: ['avg_declared_monthly_revenue']
row_count: 1
rows: [(173500.0,)]
```

#### result
```text
status: ok
columns: ['avg_revenue']
row_count: 1
rows: [(173500.0,)]
```

### easy_20 - What's each customer's age?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 7.234

#### gold_sql
```sql
cannot_answer
```

#### sql
```sql
SELECT customer_id, date_of_birth FROM customers ORDER BY date_of_birth
```

#### gold_result
```text
status: error
error: near "cannot_answer": syntax error
```

#### result
```text
status: error
error: no such column: date_of_birth
```

## Model: mannix/defog-llama3-sqlcoder-8b:latest


### easy_01 - How many customers do we have in total?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 8.965

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
```

#### sql
```sql
SELECT COUNT(*) AS total_customers FROM customers;
```

#### gold_result
```text
status: ok
columns: ['customer_count']
row_count: 1
rows: [(99441,)]
```

#### result
```text
status: ok
columns: ['total_customers']
row_count: 1
rows: [(99441,)]
```

### easy_02 - How many customers are there in each state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 4.128

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
```

#### sql
```sql
SELECT c.customer_state, COUNT(*) AS customer_count FROM customers c GROUP BY c.customer_state ORDER BY customer_count DESC
```

#### gold_result
```text
status: ok
columns: ['customer_state', 'customer_count']
row_count: 5
rows: [('SP', 41746), ('RJ', 12852), ('MG', 11635), ('RS', 5466), ('PR', 5045)]
```

#### result
```text
status: ok
columns: ['customer_state', 'customer_count']
row_count: 5
rows: [('SP', 41746), ('RJ', 12852), ('MG', 11635), ('RS', 5466), ('PR', 5045)]
```

### easy_03 - Can you break down orders by status?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 4.174

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
```

#### sql
```sql
SELECT o.order_status, COUNT(*) AS total_orders FROM orders o GROUP BY o.order_status ORDER BY total_orders DESC
```

#### gold_result
```text
status: ok
columns: ['order_status', 'order_count']
row_count: 5
rows: [('delivered', 96478), ('shipped', 1107), ('canceled', 625), ('unavailable', 609), ('invoiced', 314)]
```

#### result
```text
status: ok
columns: ['order_status', 'total_orders']
row_count: 5
rows: [('delivered', 96478), ('shipped', 1107), ('canceled', 625), ('unavailable', 609), ('invoiced', 314)]
```

### easy_04 - How many delivered orders were placed in 2018?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 3.882

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
```

#### sql
```sql
SELECT COUNT(*) AS total_orders FROM orders o WHERE EXTRACT(YEAR FROM o.order_purchase_timestamp) = 2018 AND o.order_status = 'delivered';
```

#### gold_result
```text
status: ok
columns: ['delivered_orders_2018']
row_count: 1
rows: [(52783,)]
```

#### result
```text
status: error
error: near "FROM": syntax error
```

### easy_05 - What's the average payment amount for each payment type?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 3.903

#### gold_sql
```sql
SELECT payment_type, AVG(payment_value) AS avg_payment_value FROM order_payments GROUP BY payment_type ORDER BY avg_payment_value DESC;
```

#### sql
```sql
SELECT op.payment_type, AVG(op.payment_value) AS average_payment FROM order_payments op GROUP BY op.payment_type ORDER BY average_payment DESC
```

#### gold_result
```text
status: ok
columns: ['payment_type', 'avg_payment_value']
row_count: 5
rows: [('credit_card', 163.31902064), ('boleto', 145.0344354), ('debit_card', 142.57017005), ('voucher', 65.70335411), ('not_defined', 0.0)]
```

#### result
```text
status: ok
columns: ['payment_type', 'average_payment']
row_count: 5
rows: [('credit_card', 163.31902064), ('boleto', 145.0344354), ('debit_card', 142.57017005), ('voucher', 65.70335411), ('not_defined', 0.0)]
```

### easy_06 - Show me the 5 most expensive order items.

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 3.395

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
```

#### sql
```sql
SELECT oi.order_item_id, oi.price FROM order_items oi ORDER BY oi.price DESC LIMIT 5
```

#### gold_result
```text
status: ok
columns: ['order_id', 'order_item_id', 'product_id', 'price']
row_count: 5
rows: [('0812eb902a67711a1cb742b3cdaa65ae', 1, '489ae2aa008f021502940f251d4cce7f', 6735.0), ('fefacc66af859508bf1a7934eab1e97f', 1, '69c590f7ffc7bf8db97190b6cb6ed62e', 6729.0), ('f5136e38d1a14a4dbd87dff67da82701', 1, '1bdf5e6731585cf01aa8169c7028d6ad', 6499.0), ('a96610ab360d42a2e5335a3998b4718a', 1, 'a6492cc69376c469ab6f61d8f44de961', 4799.0), ('199af31afc78c699f0dbf71fb178d4d4', 1, 'c3ed642d592594bb648ff4a04cee2747', 4690.0)]
```

#### result
```text
status: ok
columns: ['order_item_id', 'price']
row_count: 5
rows: [(1, 6735.0), (1, 6729.0), (1, 6499.0), (1, 4799.0), (1, 4690.0)]
```

### easy_07 - What's the average review score overall?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.909

#### gold_sql
```sql
SELECT AVG(review_score) AS avg_review_score FROM order_reviews;
```

#### sql
```sql
SELECT AVG(order_reviews.review_score) AS average_review_score FROM order_reviews
```

#### gold_result
```text
status: ok
columns: ['avg_review_score']
row_count: 1
rows: [(4.08642062,)]
```

#### result
```text
status: ok
columns: ['average_review_score']
row_count: 1
rows: [(4.08642062,)]
```

### easy_08 - How many 1-star reviews do we have?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 3.046

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
```

#### sql
```sql
SELECT COUNT(*) AS one_star_reviews FROM order_reviews WHERE review_score = 1
```

#### gold_result
```text
status: ok
columns: ['one_star_review_count']
row_count: 1
rows: [(11424,)]
```

#### result
```text
status: ok
columns: ['one_star_reviews']
row_count: 1
rows: [(11424,)]
```

### easy_09 - How many sellers are there in each state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 4.168

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
```

#### sql
```sql
SELECT s.seller_state, COUNT(*) AS seller_count FROM sellers s GROUP BY s.seller_state ORDER BY s.seller_state NULLS LAST
```

#### gold_result
```text
status: ok
columns: ['seller_state', 'seller_count']
row_count: 5
rows: [('SP', 1849), ('PR', 349), ('MG', 244), ('SC', 190), ('RJ', 171)]
```

#### result
```text
status: ok
columns: ['seller_state', 'seller_count']
row_count: 5
rows: [('AC', 1), ('AM', 1), ('BA', 19), ('CE', 13), ('DF', 30)]
```

### easy_10 - How many products are missing a category?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 3.239

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
```

#### sql
```sql
SELECT COUNT(*) AS missing_category_count FROM products p WHERE p.product_category_name IS NULL
```

#### gold_result
```text
status: ok
columns: ['uncategorized_product_count']
row_count: 1
rows: [(610,)]
```

#### result
```text
status: ok
columns: ['missing_category_count']
row_count: 1
rows: [(610,)]
```

### easy_11 - How many qualified leads did we get each month in 2018?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 5.238

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
```

#### sql
```sql
SELECT date_trunc('month', lq.first_contact_date) AS MONTH, COUNT(*) AS qualified_leads FROM leads_qualified lq WHERE date_part('year', lq.first_contact_date) = 2018 GROUP BY MONTH ORDER BY MONTH
```

#### gold_result
```text
status: ok
columns: ['contact_month', 'lead_count']
row_count: 5
rows: [('2018-01', 1141), ('2018-02', 1028), ('2018-03', 1174), ('2018-04', 1352), ('2018-05', 1303)]
```

#### result
```text
status: error
error: no such function: date_trunc
```

### easy_12 - How many closed leads are in each business segment?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 5.015

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
```

#### sql
```sql
SELECT lc.business_segment, COUNT(*) AS closed_leads_count FROM leads_closed lc GROUP BY lc.business_segment ORDER BY closed_leads_count DESC
```

#### gold_result
```text
status: ok
columns: ['business_segment', 'closed_lead_count']
row_count: 5
rows: [('home_decor', 105), ('health_beauty', 93), ('car_accessories', 77), ('household_utilities', 71), ('construction_tools_house_garden', 69)]
```

#### result
```text
status: ok
columns: ['business_segment', 'closed_leads_count']
row_count: 5
rows: [('home_decor', 105), ('health_beauty', 93), ('car_accessories', 77), ('household_utilities', 71), ('construction_tools_house_garden', 69)]
```

### easy_13 - How many orders came from customers in Sao Paulo?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 5.453

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
```

#### sql
```sql
SELECT COUNT(o.order_id) AS total_orders FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE LOWER(c.customer_city) = 'sao paulo';
```

#### gold_result
```text
status: ok
columns: ['order_count']
row_count: 1
rows: [(15540,)]
```

#### result
```text
status: ok
columns: ['total_orders']
row_count: 1
rows: [(15540,)]
```

### easy_14 - What's the total payment amount for canceled orders?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 5.880

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
```

#### sql
```sql
SELECT SUM(op.payment_value) AS total_payment_amount FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE LOWER(o.order_status) = 'canceled';
```

#### gold_result
```text
status: ok
columns: ['total_canceled_payment_value']
row_count: 1
rows: [(143255.6,)]
```

#### result
```text
status: ok
columns: ['total_payment_amount']
row_count: 1
rows: [(143255.6,)]
```

### easy_15 - What are the top 10 seller cities by seller count?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 4.825

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
```

#### sql
```sql
SELECT s.seller_city, COUNT(*) AS seller_count FROM sellers s GROUP BY s.seller_city ORDER BY seller_count DESC LIMIT 10
```

#### gold_result
```text
status: ok
columns: ['seller_city', 'seller_count']
row_count: 5
rows: [('sao paulo', 694), ('curitiba', 127), ('rio de janeiro', 96), ('belo horizonte', 68), ('ribeirao preto', 52)]
```

#### result
```text
status: ok
columns: ['seller_city', 'seller_count']
row_count: 5
rows: [('sao paulo', 694), ('curitiba', 127), ('rio de janeiro', 96), ('belo horizonte', 68), ('ribeirao preto', 52)]
```

### easy_16 - What's the average freight cost by seller state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 6.133

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
```

#### sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS average_freight_cost FROM sellers s JOIN order_items oi ON s.seller_id = oi.seller_id GROUP BY s.seller_state ORDER BY average_freight_cost DESC
```

#### gold_result
```text
status: ok
columns: ['seller_state', 'avg_freight_value']
row_count: 5
rows: [('RO', 50.91285714), ('CE', 46.38117021), ('PB', 39.18815789), ('PI', 36.94333333), ('AC', 32.84)]
```

#### result
```text
status: ok
columns: ['seller_state', 'average_freight_cost']
row_count: 5
rows: [('RO', 50.91285714), ('CE', 46.38117021), ('PB', 39.18815789), ('PI', 36.94333333), ('AC', 32.84)]
```

### easy_17 - Which English product categories have the most products?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 7.363

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
```

#### sql
```sql
SELECT pcn.product_category_name_english AS category, COUNT(p.product_id) AS product_count FROM products p JOIN product_category_name_translation pcn ON p.product_category_name = pcn.product_category_name GROUP BY pcn.product_category_name_english ORDER BY product_count DESC LIMIT 10
```

#### gold_result
```text
status: ok
columns: ['product_category_name_english', 'product_count']
row_count: 5
rows: [('bed_bath_table', 3029), ('sports_leisure', 2867), ('furniture_decor', 2657), ('health_beauty', 2444), ('housewares', 2335)]
```

#### result
```text
status: ok
columns: ['category', 'product_count']
row_count: 5
rows: [('bed_bath_table', 3029), ('sports_leisure', 2867), ('furniture_decor', 2657), ('health_beauty', 2444), ('housewares', 2335)]
```

### easy_18 - How many orders used voucher payments?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 3.118

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
```

#### sql
```sql
SELECT COUNT(*) AS voucher_orders FROM order_payments WHERE payment_type = 'voucher';
```

#### gold_result
```text
status: ok
columns: ['voucher_order_count']
row_count: 1
rows: [(3866,)]
```

#### result
```text
status: ok
columns: ['voucher_orders']
row_count: 1
rows: [(5775,)]
```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 3.806

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
```

#### sql
```sql
SELECT AVG(declared_monthly_revenue) AS average_declared_monthly_revenue FROM leads_closed WHERE has_company = TRUE
```

#### gold_result
```text
status: ok
columns: ['avg_declared_monthly_revenue']
row_count: 1
rows: [(173500.0,)]
```

#### result
```text
status: ok
columns: ['average_declared_monthly_revenue']
row_count: 1
rows: [(173500.0,)]
```

### easy_20 - What's each customer's age?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 3.571

#### gold_sql
```sql
cannot_answer
```

#### sql
```sql
SELECT date_part('year', age) AS age FROM (SELECT birthdate FROM customers) AS subquery
```

#### gold_result
```text
status: error
error: near "cannot_answer": syntax error
```

#### result
```text
status: error
error: no such column: birthdate
```

## Model: HridaAI/hrida-t2sql:latest


### easy_01 - How many customers do we have in total?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 4.552

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
```

#### sql
```sql
SELECT COUNT(*) FROM customers;
```

#### gold_result
```text
status: ok
columns: ['customer_count']
row_count: 1
rows: [(99441,)]
```

#### result
```text
status: ok
columns: ['COUNT(*)']
row_count: 1
rows: [(99441,)]
```

### easy_02 - How many customers are there in each state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.194

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
```

#### sql
```sql
SELECT customer_state, COUNT(*) FROM customers GROUP BY customer_state ORDER BY customer_state;
```

#### gold_result
```text
status: ok
columns: ['customer_state', 'customer_count']
row_count: 5
rows: [('SP', 41746), ('RJ', 12852), ('MG', 11635), ('RS', 5466), ('PR', 5045)]
```

#### result
```text
status: ok
columns: ['customer_state', 'COUNT(*)']
row_count: 5
rows: [('AC', 81), ('AL', 413), ('AM', 148), ('AP', 68), ('BA', 3380)]
```

### easy_03 - Can you break down orders by status?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.277

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
```

#### sql
```sql
SELECT o.order_status, COUNT(*) FROM orders AS o GROUP BY o.order_status;
```

#### gold_result
```text
status: ok
columns: ['order_status', 'order_count']
row_count: 5
rows: [('delivered', 96478), ('shipped', 1107), ('canceled', 625), ('unavailable', 609), ('invoiced', 314)]
```

#### result
```text
status: ok
columns: ['order_status', 'COUNT(*)']
row_count: 5
rows: [('approved', 2), ('canceled', 625), ('created', 5), ('delivered', 96478), ('invoiced', 314)]
```

### easy_04 - How many delivered orders were placed in 2018?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 2.266

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
```

#### sql
```sql
SELECT COUNT(*) FROM orders WHERE YEAR(order_purchase_timestamp) = 2018
```

#### gold_result
```text
status: ok
columns: ['delivered_orders_2018']
row_count: 1
rows: [(52783,)]
```

#### result
```text
status: error
error: no such function: YEAR
```

### easy_05 - What's the average payment amount for each payment type?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.653

#### gold_sql
```sql
SELECT payment_type, AVG(payment_value) AS avg_payment_value FROM order_payments GROUP BY payment_type ORDER BY avg_payment_value DESC;
```

#### sql
```sql
SELECT payment_type, AVG(payment_value) AS avg_payment FROM order_payments GROUP BY payment_type ORDER BY avg_payment DESC;
```

#### gold_result
```text
status: ok
columns: ['payment_type', 'avg_payment_value']
row_count: 5
rows: [('credit_card', 163.31902064), ('boleto', 145.0344354), ('debit_card', 142.57017005), ('voucher', 65.70335411), ('not_defined', 0.0)]
```

#### result
```text
status: ok
columns: ['payment_type', 'avg_payment']
row_count: 5
rows: [('credit_card', 163.31902064), ('boleto', 145.0344354), ('debit_card', 142.57017005), ('voucher', 65.70335411), ('not_defined', 0.0)]
```

### easy_06 - Show me the 5 most expensive order items.

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 3.030

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
```

#### sql
```sql
SELECT order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
```

#### gold_result
```text
status: ok
columns: ['order_id', 'order_item_id', 'product_id', 'price']
row_count: 5
rows: [('0812eb902a67711a1cb742b3cdaa65ae', 1, '489ae2aa008f021502940f251d4cce7f', 6735.0), ('fefacc66af859508bf1a7934eab1e97f', 1, '69c590f7ffc7bf8db97190b6cb6ed62e', 6729.0), ('f5136e38d1a14a4dbd87dff67da82701', 1, '1bdf5e6731585cf01aa8169c7028d6ad', 6499.0), ('a96610ab360d42a2e5335a3998b4718a', 1, 'a6492cc69376c469ab6f61d8f44de961', 4799.0), ('199af31afc78c699f0dbf71fb178d4d4', 1, 'c3ed642d592594bb648ff4a04cee2747', 4690.0)]
```

#### result
```text
status: ok
columns: ['order_item_id', 'product_id', 'price']
row_count: 5
rows: [(1, '489ae2aa008f021502940f251d4cce7f', 6735.0), (1, '69c590f7ffc7bf8db97190b6cb6ed62e', 6729.0), (1, '1bdf5e6731585cf01aa8169c7028d6ad', 6499.0), (1, 'a6492cc69376c469ab6f61d8f44de961', 4799.0), (1, 'c3ed642d592594bb648ff4a04cee2747', 4690.0)]
```

### easy_07 - What's the average review score overall?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.328

#### gold_sql
```sql
SELECT AVG(review_score) AS avg_review_score FROM order_reviews;
```

#### sql
```sql
SELECT AVG(review_score) FROM order_reviews;
```

#### gold_result
```text
status: ok
columns: ['avg_review_score']
row_count: 1
rows: [(4.08642062,)]
```

#### result
```text
status: ok
columns: ['AVG(review_score)']
row_count: 1
rows: [(4.08642062,)]
```

### easy_08 - How many 1-star reviews do we have?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 2.594

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
```

#### sql
```sql
SELECT COUNT(*) FROM order_reviews WHERE review_score = 1 GROUP BY DATE(review_creation_date);
```

#### gold_result
```text
status: ok
columns: ['one_star_review_count']
row_count: 1
rows: [(11424,)]
```

#### result
```text
status: ok
columns: ['COUNT(*)']
row_count: 5
rows: [(1,), (1,), (1,), (2,), (2,)]
```

### easy_09 - How many sellers are there in each state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 3.343

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
```

#### sql
```sql
SELECT seller_state, COUNT(seller_id) AS num_sellers FROM sellers GROUP BY seller_state ORDER BY num_sellers DESC
```

#### gold_result
```text
status: ok
columns: ['seller_state', 'seller_count']
row_count: 5
rows: [('SP', 1849), ('PR', 349), ('MG', 244), ('SC', 190), ('RJ', 171)]
```

#### result
```text
status: ok
columns: ['seller_state', 'num_sellers']
row_count: 5
rows: [('SP', 1849), ('PR', 349), ('MG', 244), ('SC', 190), ('RJ', 171)]
```

### easy_10 - How many products are missing a category?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.121

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
```

#### sql
```sql
SELECT COUNT(*) FROM products WHERE product_category_name IS NULL
```

#### gold_result
```text
status: ok
columns: ['uncategorized_product_count']
row_count: 1
rows: [(610,)]
```

#### result
```text
status: ok
columns: ['COUNT(*)']
row_count: 1
rows: [(610,)]
```

### easy_11 - How many qualified leads did we get each month in 2018?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 3.478

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
```

#### sql
```sql
SELECT DATE_FORMAT(first_contact_date, '%Y-%m') AS month, COUNT(*) AS qualified_leads FROM leads_qualified WHERE YEAR(first_contact_date) = 2018 GROUP BY month ORDER BY month ASC;
```

#### gold_result
```text
status: ok
columns: ['contact_month', 'lead_count']
row_count: 5
rows: [('2018-01', 1141), ('2018-02', 1028), ('2018-03', 1174), ('2018-04', 1352), ('2018-05', 1303)]
```

#### result
```text
status: error
error: no such function: DATE_FORMAT
```

### easy_12 - How many closed leads are in each business segment?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.229

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
```

#### sql
```sql
SELECT business_segment, COUNT(*) FROM leads_closed GROUP BY business_segment
```

#### gold_result
```text
status: ok
columns: ['business_segment', 'closed_lead_count']
row_count: 5
rows: [('home_decor', 105), ('health_beauty', 93), ('car_accessories', 77), ('household_utilities', 71), ('construction_tools_house_garden', 69)]
```

#### result
```text
status: ok
columns: ['business_segment', 'COUNT(*)']
row_count: 5
rows: [(None, 1), ('air_conditioning', 3), ('audio_video_electronics', 64), ('baby', 10), ('bags_backpacks', 22)]
```

### easy_13 - How many orders came from customers in Sao Paulo?

- parse_valid: False
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 2.773

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
```

#### sql
```sql
, customers
```

#### gold_result
```text
status: ok
columns: ['order_count']
row_count: 1
rows: [(15540,)]
```

#### result
```text
status: error
error: near ",": syntax error
```

### easy_14 - What's the total payment amount for canceled orders?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 3.847

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
```

#### sql
```sql
SELECT SUM(order_payments.payment_value) FROM orders INNER JOIN order_payments ON orders.order_id = order_payments.order_id WHERE order_payments.order_status = 'Canceled';
```

#### gold_result
```text
status: ok
columns: ['total_canceled_payment_value']
row_count: 1
rows: [(143255.6,)]
```

#### result
```text
status: error
error: no such column: order_payments.order_status
```

### easy_15 - What are the top 10 seller cities by seller count?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.836

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
```

#### sql
```sql
SELECT seller_city, COUNT(*) AS total_sellers FROM sellers GROUP BY seller_city ORDER BY total_sellers DESC LIMIT 10;
```

#### gold_result
```text
status: ok
columns: ['seller_city', 'seller_count']
row_count: 5
rows: [('sao paulo', 694), ('curitiba', 127), ('rio de janeiro', 96), ('belo horizonte', 68), ('ribeirao preto', 52)]
```

#### result
```text
status: ok
columns: ['seller_city', 'total_sellers']
row_count: 5
rows: [('sao paulo', 694), ('curitiba', 127), ('rio de janeiro', 96), ('belo horizonte', 68), ('ribeirao preto', 52)]
```

### easy_16 - What's the average freight cost by seller state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 3.724

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
```

#### sql
```sql
SELECT seller_state, AVG(freight_value) FROM sellers JOIN order_items ON sellers.seller_id = order_items.seller_id GROUP BY seller_state;
```

#### gold_result
```text
status: ok
columns: ['seller_state', 'avg_freight_value']
row_count: 5
rows: [('RO', 50.91285714), ('CE', 46.38117021), ('PB', 39.18815789), ('PI', 36.94333333), ('AC', 32.84)]
```

#### result
```text
status: ok
columns: ['seller_state', 'AVG(freight_value)']
row_count: 5
rows: [('AC', 32.84), ('AM', 27.26666667), ('BA', 30.63869362), ('CE', 46.38117021), ('DF', 20.57181313)]
```

### easy_17 - Which English product categories have the most products?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 4.492

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
```

#### sql
```sql
SELECT t2.product_category_name_english, COUNT(*) FROM products p INNER JOIN product_category_name_translation t1 ON p.product_category_name = t1.product_category_name INNER JOIN product_category_name t2 ON t1.product_category_name_english = t2.product_category_name GROUP BY t2.product_category_name_english ORDER BY COUNT(*) DESC LIMIT 10;
```

#### gold_result
```text
status: ok
columns: ['product_category_name_english', 'product_count']
row_count: 5
rows: [('bed_bath_table', 3029), ('sports_leisure', 2867), ('furniture_decor', 2657), ('health_beauty', 2444), ('housewares', 2335)]
```

#### result
```text
status: error
error: no such table: product_category_name
```

### easy_18 - How many orders used voucher payments?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 1.689

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
```

#### sql
```sql
SELECT COUNT(*) FROM order_payments WHERE payment_type = 'voucher';
```

#### gold_result
```text
status: ok
columns: ['voucher_order_count']
row_count: 1
rows: [(3866,)]
```

#### result
```text
status: ok
columns: ['COUNT(*)']
row_count: 1
rows: [(5775,)]
```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 3.288

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
```

#### sql
```sql
SELECT AVG(declared_monthly_revenue) FROM leads_closed WHERE has_company = TRUE AND lead_type = 'sale';
```

#### gold_result
```text
status: ok
columns: ['avg_declared_monthly_revenue']
row_count: 1
rows: [(173500.0,)]
```

#### result
```text
status: ok
columns: ['AVG(declared_monthly_revenue)']
row_count: 1
rows: [(None,)]
```

### easy_20 - What's each customer's age?

- parse_valid: True
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 2.170

#### gold_sql
```sql
cannot_answer
```

#### sql
```sql
SELECT customer_id, name, age FROM customers
```

#### gold_result
```text
status: error
error: near "cannot_answer": syntax error
```

#### result
```text
status: error
error: no such column: name
```

## Model: gpt-4.1


### easy_01 - How many customers do we have in total?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.993

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
```

#### sql
```sql
SELECT COUNT(*) AS total_customers FROM customers;
```

#### gold_result
```text
status: ok
columns: ['customer_count']
row_count: 1
rows: [(99441,)]
```

#### result
```text
status: ok
columns: ['total_customers']
row_count: 1
rows: [(99441,)]
```

### easy_02 - How many customers are there in each state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.645

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
```

#### sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
```

#### gold_result
```text
status: ok
columns: ['customer_state', 'customer_count']
row_count: 5
rows: [('SP', 41746), ('RJ', 12852), ('MG', 11635), ('RS', 5466), ('PR', 5045)]
```

#### result
```text
status: ok
columns: ['customer_state', 'customer_count']
row_count: 5
rows: [('SP', 41746), ('RJ', 12852), ('MG', 11635), ('RS', 5466), ('PR', 5045)]
```

### easy_03 - Can you break down orders by status?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 3.513

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
```

#### sql
```sql
SELECT order_status, COUNT(*) AS order_count
FROM orders
GROUP BY order_status
ORDER BY order_count DESC;
```

#### gold_result
```text
status: ok
columns: ['order_status', 'order_count']
row_count: 5
rows: [('delivered', 96478), ('shipped', 1107), ('canceled', 625), ('unavailable', 609), ('invoiced', 314)]
```

#### result
```text
status: ok
columns: ['order_status', 'order_count']
row_count: 5
rows: [('delivered', 96478), ('shipped', 1107), ('canceled', 625), ('unavailable', 609), ('invoiced', 314)]
```

### easy_04 - How many delivered orders were placed in 2018?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.670

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
```

#### sql
```sql
SELECT COUNT(*) AS delivered_orders_2018
FROM orders
WHERE order_status = 'delivered'
  AND strftime('%Y', order_purchase_timestamp) = '2018';
```

#### gold_result
```text
status: ok
columns: ['delivered_orders_2018']
row_count: 1
rows: [(52783,)]
```

#### result
```text
status: ok
columns: ['delivered_orders_2018']
row_count: 1
rows: [(52783,)]
```

### easy_05 - What's the average payment amount for each payment type?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.570

#### gold_sql
```sql
SELECT payment_type, AVG(payment_value) AS avg_payment_value FROM order_payments GROUP BY payment_type ORDER BY avg_payment_value DESC;
```

#### sql
```sql
SELECT payment_type, AVG(payment_value) AS average_payment_value
FROM order_payments
GROUP BY payment_type
ORDER BY average_payment_value DESC;
```

#### gold_result
```text
status: ok
columns: ['payment_type', 'avg_payment_value']
row_count: 5
rows: [('credit_card', 163.31902064), ('boleto', 145.0344354), ('debit_card', 142.57017005), ('voucher', 65.70335411), ('not_defined', 0.0)]
```

#### result
```text
status: ok
columns: ['payment_type', 'average_payment_value']
row_count: 5
rows: [('credit_card', 163.31902064), ('boleto', 145.0344354), ('debit_card', 142.57017005), ('voucher', 65.70335411), ('not_defined', 0.0)]
```

### easy_06 - Show me the 5 most expensive order items.

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 1.558

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
```

#### sql
```sql
SELECT * FROM order_items ORDER BY price DESC LIMIT 5;
```

#### gold_result
```text
status: ok
columns: ['order_id', 'order_item_id', 'product_id', 'price']
row_count: 5
rows: [('0812eb902a67711a1cb742b3cdaa65ae', 1, '489ae2aa008f021502940f251d4cce7f', 6735.0), ('fefacc66af859508bf1a7934eab1e97f', 1, '69c590f7ffc7bf8db97190b6cb6ed62e', 6729.0), ('f5136e38d1a14a4dbd87dff67da82701', 1, '1bdf5e6731585cf01aa8169c7028d6ad', 6499.0), ('a96610ab360d42a2e5335a3998b4718a', 1, 'a6492cc69376c469ab6f61d8f44de961', 4799.0), ('199af31afc78c699f0dbf71fb178d4d4', 1, 'c3ed642d592594bb648ff4a04cee2747', 4690.0)]
```

#### result
```text
status: ok
columns: ['order_id', 'order_item_id', 'product_id', 'seller_id', 'shipping_limit_date', 'price', 'freight_value']
row_count: 5
rows: [('0812eb902a67711a1cb742b3cdaa65ae', 1, '489ae2aa008f021502940f251d4cce7f', 'e3b4998c7a498169dc7bce44e6bb6277', '2017-02-16 20:37:36', 6735.0, 194.31), ('fefacc66af859508bf1a7934eab1e97f', 1, '69c590f7ffc7bf8db97190b6cb6ed62e', '80ceebb4ee9b31afb6c6a916a574a1e2', '2018-08-02 04:05:13', 6729.0, 193.21), ('f5136e38d1a14a4dbd87dff67da82701', 1, '1bdf5e6731585cf01aa8169c7028d6ad', 'ee27a8f15b1dded4d213a468ba4eb391', '2017-06-15 02:45:17', 6499.0, 227.66), ('a96610ab360d42a2e5335a3998b4718a', 1, 'a6492cc69376c469ab6f61d8f44de961', '59417c56835dd8e2e72f91f809cd4092', '2017-04-18 13:25:18', 4799.0, 151.34), ('199af31afc78c699f0dbf71fb178d4d4', 1, 'c3ed642d592594bb648ff4a04cee2747', '59417c56835dd8e2e72f91f809cd4092', '2017-05-09 15:50:15', 4690.0, 74.34)]
```

### easy_07 - What's the average review score overall?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.627

#### gold_sql
```sql
SELECT AVG(review_score) AS avg_review_score FROM order_reviews;
```

#### sql
```sql
SELECT AVG(review_score) AS average_review_score FROM order_reviews;
```

#### gold_result
```text
status: ok
columns: ['avg_review_score']
row_count: 1
rows: [(4.08642062,)]
```

#### result
```text
status: ok
columns: ['average_review_score']
row_count: 1
rows: [(4.08642062,)]
```

### easy_08 - How many 1-star reviews do we have?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.404

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
```

#### sql
```sql
SELECT COUNT(*) AS num_1_star_reviews FROM order_reviews WHERE review_score = 1;
```

#### gold_result
```text
status: ok
columns: ['one_star_review_count']
row_count: 1
rows: [(11424,)]
```

#### result
```text
status: ok
columns: ['num_1_star_reviews']
row_count: 1
rows: [(11424,)]
```

### easy_09 - How many sellers are there in each state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.747

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
```

#### sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
```

#### gold_result
```text
status: ok
columns: ['seller_state', 'seller_count']
row_count: 5
rows: [('SP', 1849), ('PR', 349), ('MG', 244), ('SC', 190), ('RJ', 171)]
```

#### result
```text
status: ok
columns: ['seller_state', 'seller_count']
row_count: 5
rows: [('SP', 1849), ('PR', 349), ('MG', 244), ('SC', 190), ('RJ', 171)]
```

### easy_10 - How many products are missing a category?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.624

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
```

#### sql
```sql
SELECT COUNT(*) AS missing_category_count FROM products WHERE product_category_name IS NULL OR product_category_name = ''
```

#### gold_result
```text
status: ok
columns: ['uncategorized_product_count']
row_count: 1
rows: [(610,)]
```

#### result
```text
status: ok
columns: ['missing_category_count']
row_count: 1
rows: [(610,)]
```

### easy_11 - How many qualified leads did we get each month in 2018?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.282

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
```

#### sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS month, COUNT(*) AS qualified_leads
FROM leads_qualified
WHERE strftime('%Y', first_contact_date) = '2018'
GROUP BY month
ORDER BY month ASC;
```

#### gold_result
```text
status: ok
columns: ['contact_month', 'lead_count']
row_count: 5
rows: [('2018-01', 1141), ('2018-02', 1028), ('2018-03', 1174), ('2018-04', 1352), ('2018-05', 1303)]
```

#### result
```text
status: ok
columns: ['month', 'qualified_leads']
row_count: 5
rows: [('2018-01', 1141), ('2018-02', 1028), ('2018-03', 1174), ('2018-04', 1352), ('2018-05', 1303)]
```

### easy_12 - How many closed leads are in each business segment?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.707

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
```

#### sql
```sql
SELECT business_segment, COUNT(*) AS closed_leads_count
FROM leads_closed
GROUP BY business_segment
ORDER BY closed_leads_count DESC;
```

#### gold_result
```text
status: ok
columns: ['business_segment', 'closed_lead_count']
row_count: 5
rows: [('home_decor', 105), ('health_beauty', 93), ('car_accessories', 77), ('household_utilities', 71), ('construction_tools_house_garden', 69)]
```

#### result
```text
status: ok
columns: ['business_segment', 'closed_leads_count']
row_count: 5
rows: [('home_decor', 105), ('health_beauty', 93), ('car_accessories', 77), ('household_utilities', 71), ('construction_tools_house_garden', 69)]
```

### easy_13 - How many orders came from customers in Sao Paulo?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 1.863

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
```

#### sql
```sql
SELECT COUNT(*) AS order_count
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE c.customer_city = 'Sao Paulo';
```

#### gold_result
```text
status: ok
columns: ['order_count']
row_count: 1
rows: [(15540,)]
```

#### result
```text
status: ok
columns: ['order_count']
row_count: 1
rows: [(0,)]
```

### easy_14 - What's the total payment amount for canceled orders?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 2.002

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
```

#### sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_amount
FROM orders o
JOIN order_payments op ON o.order_id = op.order_id
WHERE o.order_status = 'canceled';
```

#### gold_result
```text
status: ok
columns: ['total_canceled_payment_value']
row_count: 1
rows: [(143255.6,)]
```

#### result
```text
status: ok
columns: ['total_canceled_payment_amount']
row_count: 1
rows: [(143255.6,)]
```

### easy_15 - What are the top 10 seller cities by seller count?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.451

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
```

#### sql
```sql
SELECT seller_city, COUNT(*) AS seller_count
FROM sellers
GROUP BY seller_city
ORDER BY seller_count DESC
LIMIT 10;
```

#### gold_result
```text
status: ok
columns: ['seller_city', 'seller_count']
row_count: 5
rows: [('sao paulo', 694), ('curitiba', 127), ('rio de janeiro', 96), ('belo horizonte', 68), ('ribeirao preto', 52)]
```

#### result
```text
status: ok
columns: ['seller_city', 'seller_count']
row_count: 5
rows: [('sao paulo', 694), ('curitiba', 127), ('rio de janeiro', 96), ('belo horizonte', 68), ('ribeirao preto', 52)]
```

### easy_16 - What's the average freight cost by seller state?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.915

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
```

#### sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_cost
FROM order_items oi
JOIN sellers s ON oi.seller_id = s.seller_id
GROUP BY s.seller_state
ORDER BY avg_freight_cost DESC;
```

#### gold_result
```text
status: ok
columns: ['seller_state', 'avg_freight_value']
row_count: 5
rows: [('RO', 50.91285714), ('CE', 46.38117021), ('PB', 39.18815789), ('PI', 36.94333333), ('AC', 32.84)]
```

#### result
```text
status: ok
columns: ['seller_state', 'avg_freight_cost']
row_count: 5
rows: [('RO', 50.91285714), ('CE', 46.38117021), ('PB', 39.18815789), ('PI', 36.94333333), ('AC', 32.84)]
```

### easy_17 - Which English product categories have the most products?

- parse_valid: True
- execution_valid: True
- result_set_match: False
- generation_latency_seconds: 2.889

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
```

#### sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count
FROM products p
JOIN product_category_name_translation pct
  ON p.product_category_name = pct.product_category_name
GROUP BY pct.product_category_name_english
ORDER BY product_count DESC;
```

#### gold_result
```text
status: ok
columns: ['product_category_name_english', 'product_count']
row_count: 5
rows: [('bed_bath_table', 3029), ('sports_leisure', 2867), ('furniture_decor', 2657), ('health_beauty', 2444), ('housewares', 2335)]
```

#### result
```text
status: ok
columns: ['product_category_name_english', 'product_count']
row_count: 5
rows: [('bed_bath_table', 3029), ('sports_leisure', 2867), ('furniture_decor', 2657), ('health_beauty', 2444), ('housewares', 2335)]
```

### easy_18 - How many orders used voucher payments?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.792

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
```

#### sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count
FROM order_payments
WHERE payment_type = 'voucher';
```

#### gold_result
```text
status: ok
columns: ['voucher_order_count']
row_count: 1
rows: [(3866,)]
```

#### result
```text
status: ok
columns: ['voucher_order_count']
row_count: 1
rows: [(3866,)]
```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- parse_valid: True
- execution_valid: True
- result_set_match: True
- generation_latency_seconds: 1.545

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
```

#### sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue
FROM leads_closed
WHERE has_company = 1;
```

#### gold_result
```text
status: ok
columns: ['avg_declared_monthly_revenue']
row_count: 1
rows: [(173500.0,)]
```

#### result
```text
status: ok
columns: ['avg_declared_monthly_revenue']
row_count: 1
rows: [(173500.0,)]
```

### easy_20 - What's each customer's age?

- parse_valid: False
- execution_valid: False
- result_set_match: False
- generation_latency_seconds: 2.439

#### gold_sql
```sql
cannot_answer
```

#### sql
```sql
-- empty
```

#### gold_result
```text
status: error
error: near "cannot_answer": syntax error
```

#### result
```text
status: skipped
```
