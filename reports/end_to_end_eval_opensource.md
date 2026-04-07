# End-to-End Evaluation Report

Model for answer: qwen2.5:7b

Model for schema selection: qwen2.5:7b

Model for SQL: mannix/defog-llama3-sqlcoder-8b:latest

Dataset size: 20 questions

## Summary

| metric | value |
| --- | ---: |
| pipeline_success_rate | 0.900 |
| sql_result_accuracy | 0.600 |
| answer_faithfulness_rate | 0.650 |
| avg_answer_faithfulness_score | 0.575 |
| cannot_answer_accuracy | 0.950 |

## Status Breakdown

- completed: 18
- execution_failed: 2

## Error Stage Breakdown

- execution: 2

### easy_01 - How many customers do we have in total?

- status: completed
- error_stage: none
- sql_result_match: False
- cannot_answer_match: True
- answer_faithful: False
- answer_faithfulness_score: 0.000
- answer_faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
```

#### predicted_sql
```sql
SELECT COUNT(DISTINCT c.customer_unique_id) AS total_customers FROM customers c
```

#### gold_result
```json
{
  "columns": [
    "customer_count"
  ],
  "row_count": 1,
  "rows": [
    [
      99441
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "total_customers"
  ],
  "row_count": 1,
  "rows": [
    [
      96096
    ]
  ]
}
```

#### predicted_answer
```text
We have a total of 96,096 customers.
```

### easy_02 - How many customers are there in each state?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
```

#### predicted_sql
```sql
SELECT c.customer_state, COUNT(*) AS customer_count FROM customers c GROUP BY c.customer_state ORDER BY c.customer_state NULLS LAST
```

#### gold_result
```json
{
  "columns": [
    "customer_state",
    "customer_count"
  ],
  "row_count": 27,
  "rows": [
    [
      "SP",
      41746
    ],
    [
      "RJ",
      12852
    ],
    [
      "MG",
      11635
    ],
    [
      "RS",
      5466
    ],
    [
      "PR",
      5045
    ],
    [
      "SC",
      3637
    ],
    [
      "BA",
      3380
    ],
    [
      "DF",
      2140
    ],
    [
      "ES",
      2033
    ],
    [
      "GO",
      2020
    ],
    [
      "PE",
      1652
    ],
    [
      "CE",
      1336
    ],
    [
      "PA",
      975
    ],
    [
      "MT",
      907
    ],
    [
      "MA",
      747
    ],
    [
      "MS",
      715
    ],
    [
      "PB",
      536
    ],
    [
      "PI",
      495
    ],
    [
      "RN",
      485
    ],
    [
      "AL",
      413
    ],
    [
      "SE",
      350
    ],
    [
      "TO",
      280
    ],
    [
      "RO",
      253
    ],
    [
      "AM",
      148
    ],
    [
      "AC",
      81
    ],
    [
      "AP",
      68
    ],
    [
      "RR",
      46
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "customer_state",
    "customer_count"
  ],
  "row_count": 27,
  "rows": [
    [
      "AC",
      81
    ],
    [
      "AL",
      413
    ],
    [
      "AM",
      148
    ],
    [
      "AP",
      68
    ],
    [
      "BA",
      3380
    ],
    [
      "CE",
      1336
    ],
    [
      "DF",
      2140
    ],
    [
      "ES",
      2033
    ],
    [
      "GO",
      2020
    ],
    [
      "MA",
      747
    ],
    [
      "MG",
      11635
    ],
    [
      "MS",
      715
    ],
    [
      "MT",
      907
    ],
    [
      "PA",
      975
    ],
    [
      "PB",
      536
    ],
    [
      "PE",
      1652
    ],
    [
      "PI",
      495
    ],
    [
      "PR",
      5045
    ],
    [
      "RJ",
      12852
    ],
    [
      "RN",
      485
    ],
    [
      "RO",
      253
    ],
    [
      "RR",
      46
    ],
    [
      "RS",
      5466
    ],
    [
      "SC",
      3637
    ],
    [
      "SE",
      350
    ],
    [
      "SP",
      41746
    ],
    [
      "TO",
      280
    ]
  ]
}
```

#### predicted_answer
```text
There are between 81 and 41,746 customers in each state, with the highest number of customers in São Paulo (SP) and the lowest in Roraima (RR).
```

### easy_03 - Can you break down orders by status?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
```

#### predicted_sql
```sql
SELECT o.order_status, COUNT(*) AS total_orders FROM orders o GROUP BY o.order_status ORDER BY o.order_status NULLS LAST
```

#### gold_result
```json
{
  "columns": [
    "order_status",
    "order_count"
  ],
  "row_count": 8,
  "rows": [
    [
      "delivered",
      96478
    ],
    [
      "shipped",
      1107
    ],
    [
      "canceled",
      625
    ],
    [
      "unavailable",
      609
    ],
    [
      "invoiced",
      314
    ],
    [
      "processing",
      301
    ],
    [
      "created",
      5
    ],
    [
      "approved",
      2
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "order_status",
    "total_orders"
  ],
  "row_count": 8,
  "rows": [
    [
      "approved",
      2
    ],
    [
      "canceled",
      625
    ],
    [
      "created",
      5
    ],
    [
      "delivered",
      96478
    ],
    [
      "invoiced",
      314
    ],
    [
      "processing",
      301
    ],
    [
      "shipped",
      1107
    ],
    [
      "unavailable",
      609
    ]
  ]
}
```

#### predicted_answer
```text
Orders have been broken down by status, showing the total count for each status. Here are the results:

- 96,478 delivered orders
- 132,057 canceled, processing, and unavailable orders combined
- 322 approved, created, invoiced, and shipped orders combined
```

### easy_04 - How many delivered orders were placed in 2018?

- status: execution_failed
- error_stage: execution
- sql_result_match: False
- cannot_answer_match: True
- answer_faithful: False
- answer_faithfulness_score: 0.000
- error_message: near "FROM": syntax error
- answer_faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
```

#### predicted_sql
```sql
SELECT COUNT(*) AS total_orders FROM orders o WHERE EXTRACT(YEAR FROM o.order_delivered_carrier_date) = 2018 AND LOWER(o.order_status) LIKE '%delivered%';
```

#### gold_result
```json
{
  "columns": [
    "delivered_orders_2018"
  ],
  "row_count": 1,
  "rows": [
    [
      52783
    ]
  ]
}
```

#### predicted_result
```json
null
```

#### predicted_answer
```text
near "FROM": syntax error
```

### easy_05 - What's the average payment amount for each payment type?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT payment_type, AVG(payment_value) AS avg_payment_value FROM order_payments GROUP BY payment_type ORDER BY avg_payment_value DESC;
```

#### predicted_sql
```sql
SELECT op.payment_type, AVG(op.payment_value) AS average_payment FROM order_payments op GROUP BY op.payment_type ORDER BY op.payment_type
```

#### gold_result
```json
{
  "columns": [
    "payment_type",
    "avg_payment_value"
  ],
  "row_count": 5,
  "rows": [
    [
      "credit_card",
      163.31902064
    ],
    [
      "boleto",
      145.0344354
    ],
    [
      "debit_card",
      142.57017005
    ],
    [
      "voucher",
      65.70335411
    ],
    [
      "not_defined",
      0.0
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "payment_type",
    "average_payment"
  ],
  "row_count": 5,
  "rows": [
    [
      "boleto",
      145.0344354
    ],
    [
      "credit_card",
      163.31902064
    ],
    [
      "debit_card",
      142.57017005
    ],
    [
      "not_defined",
      0.0
    ],
    [
      "voucher",
      65.70335411
    ]
  ]
}
```

#### predicted_answer
```text
The average payment amount for each payment type is as follows:
- Boleto: 145.03
- Credit Card: 163.32
- Debit Card: 142.57
- Not Defined: 0.00
- Voucher: 65.70
```

### easy_06 - Show me the 5 most expensive order items.

- status: completed
- error_stage: none
- sql_result_match: False
- cannot_answer_match: True
- answer_faithful: False
- answer_faithfulness_score: 0.000
- answer_faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
```

#### predicted_sql
```sql
SELECT oi.order_item_id, oi.price FROM order_items oi ORDER BY oi.price DESC LIMIT 5
```

#### gold_result
```json
{
  "columns": [
    "order_id",
    "order_item_id",
    "product_id",
    "price"
  ],
  "row_count": 5,
  "rows": [
    [
      "0812eb902a67711a1cb742b3cdaa65ae",
      1,
      "489ae2aa008f021502940f251d4cce7f",
      6735.0
    ],
    [
      "fefacc66af859508bf1a7934eab1e97f",
      1,
      "69c590f7ffc7bf8db97190b6cb6ed62e",
      6729.0
    ],
    [
      "f5136e38d1a14a4dbd87dff67da82701",
      1,
      "1bdf5e6731585cf01aa8169c7028d6ad",
      6499.0
    ],
    [
      "a96610ab360d42a2e5335a3998b4718a",
      1,
      "a6492cc69376c469ab6f61d8f44de961",
      4799.0
    ],
    [
      "199af31afc78c699f0dbf71fb178d4d4",
      1,
      "c3ed642d592594bb648ff4a04cee2747",
      4690.0
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "order_item_id",
    "price"
  ],
  "row_count": 5,
  "rows": [
    [
      1,
      6735.0
    ],
    [
      1,
      6729.0
    ],
    [
      1,
      6499.0
    ],
    [
      1,
      4799.0
    ],
    [
      1,
      4690.0
    ]
  ]
}
```

#### predicted_answer
```text
The 5 most expensive order items have prices ranging from $4,690.00 to $6,735.00, all with the same `order_item_id`.
```

### easy_07 - What's the average review score overall?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT AVG(review_score) AS avg_review_score FROM order_reviews;
```

#### predicted_sql
```sql
SELECT AVG(review_score) AS average_review_score FROM order_reviews
```

#### gold_result
```json
{
  "columns": [
    "avg_review_score"
  ],
  "row_count": 1,
  "rows": [
    [
      4.08642062
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "average_review_score"
  ],
  "row_count": 1,
  "rows": [
    [
      4.08642062
    ]
  ]
}
```

#### predicted_answer
```text
The average review score overall is 4.086.
```

### easy_08 - How many 1-star reviews do we have?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
```

#### predicted_sql
```sql
SELECT COUNT(*) AS one_star_reviews FROM order_reviews WHERE review_score = 1
```

#### gold_result
```json
{
  "columns": [
    "one_star_review_count"
  ],
  "row_count": 1,
  "rows": [
    [
      11424
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "one_star_reviews"
  ],
  "row_count": 1,
  "rows": [
    [
      11424
    ]
  ]
}
```

#### predicted_answer
```text
We have 11,424 one-star reviews.
```

### easy_09 - How many sellers are there in each state?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 0.500

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
```

#### predicted_sql
```sql
SELECT s.seller_state, COUNT(*) AS seller_count FROM sellers s GROUP BY s.seller_state ORDER BY s.seller_state NULLS LAST
```

#### gold_result
```json
{
  "columns": [
    "seller_state",
    "seller_count"
  ],
  "row_count": 23,
  "rows": [
    [
      "SP",
      1849
    ],
    [
      "PR",
      349
    ],
    [
      "MG",
      244
    ],
    [
      "SC",
      190
    ],
    [
      "RJ",
      171
    ],
    [
      "RS",
      129
    ],
    [
      "GO",
      40
    ],
    [
      "DF",
      30
    ],
    [
      "ES",
      23
    ],
    [
      "BA",
      19
    ],
    [
      "CE",
      13
    ],
    [
      "PE",
      9
    ],
    [
      "PB",
      6
    ],
    [
      "RN",
      5
    ],
    [
      "MS",
      5
    ],
    [
      "MT",
      4
    ],
    [
      "SE",
      2
    ],
    [
      "RO",
      2
    ],
    [
      "PI",
      1
    ],
    [
      "PA",
      1
    ],
    [
      "MA",
      1
    ],
    [
      "AM",
      1
    ],
    [
      "AC",
      1
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "seller_state",
    "seller_count"
  ],
  "row_count": 23,
  "rows": [
    [
      "AC",
      1
    ],
    [
      "AM",
      1
    ],
    [
      "BA",
      19
    ],
    [
      "CE",
      13
    ],
    [
      "DF",
      30
    ],
    [
      "ES",
      23
    ],
    [
      "GO",
      40
    ],
    [
      "MA",
      1
    ],
    [
      "MG",
      244
    ],
    [
      "MS",
      5
    ],
    [
      "MT",
      4
    ],
    [
      "PA",
      1
    ],
    [
      "PB",
      6
    ],
    [
      "PE",
      9
    ],
    [
      "PI",
      1
    ],
    [
      "PR",
      349
    ],
    [
      "RJ",
      171
    ],
    [
      "RN",
      5
    ],
    [
      "RO",
      2
    ],
    [
      "RS",
      129
    ],
    [
      "SC",
      190
    ],
    [
      "SE",
      2
    ],
    [
      "SP",
      1849
    ]
  ]
}
```

#### predicted_answer
```text
There are sellers distributed across 23 states, with the highest number of sellers in São Paulo (1849) and Minas Gerais (244), followed by other states like Rio de Janeiro and Paraná.
```

### easy_10 - How many products are missing a category?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
```

#### predicted_sql
```sql
SELECT COUNT(*) AS missing_category_count FROM products p WHERE p.product_category_name IS NULL
```

#### gold_result
```json
{
  "columns": [
    "uncategorized_product_count"
  ],
  "row_count": 1,
  "rows": [
    [
      610
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "missing_category_count"
  ],
  "row_count": 1,
  "rows": [
    [
      610
    ]
  ]
}
```

#### predicted_answer
```text
There are 610 products missing a category.
```

### easy_11 - How many qualified leads did we get each month in 2018?

- status: execution_failed
- error_stage: execution
- sql_result_match: False
- cannot_answer_match: True
- answer_faithful: False
- answer_faithfulness_score: 0.000
- error_message: no such function: date_trunc
- answer_faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
```

#### predicted_sql
```sql
SELECT date_trunc('month', lq.first_contact_date) AS MONTH, COUNT(*) AS qualified_leads FROM leads_qualified lq WHERE date_part('year', lq.first_contact_date) = 2018 GROUP BY MONTH ORDER BY MONTH
```

#### gold_result
```json
{
  "columns": [
    "contact_month",
    "lead_count"
  ],
  "row_count": 5,
  "rows": [
    [
      "2018-01",
      1141
    ],
    [
      "2018-02",
      1028
    ],
    [
      "2018-03",
      1174
    ],
    [
      "2018-04",
      1352
    ],
    [
      "2018-05",
      1303
    ]
  ]
}
```

#### predicted_result
```json
null
```

#### predicted_answer
```text
no such function: date_trunc
```

### easy_12 - How many closed leads are in each business segment?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 0.500

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
```

#### predicted_sql
```sql
SELECT lc.business_segment, COUNT(*) AS closed_leads_count FROM leads_closed lc GROUP BY lc.business_segment ORDER BY lc.business_segment NULLS LAST
```

#### gold_result
```json
{
  "columns": [
    "business_segment",
    "closed_lead_count"
  ],
  "row_count": 34,
  "rows": [
    [
      "home_decor",
      105
    ],
    [
      "health_beauty",
      93
    ],
    [
      "car_accessories",
      77
    ],
    [
      "household_utilities",
      71
    ],
    [
      "construction_tools_house_garden",
      69
    ],
    [
      "audio_video_electronics",
      64
    ],
    [
      "computers",
      34
    ],
    [
      "pet",
      30
    ],
    [
      "food_supplement",
      28
    ],
    [
      "food_drink",
      26
    ],
    [
      "sports_leisure",
      25
    ],
    [
      "bed_bath_table",
      22
    ],
    [
      "bags_backpacks",
      22
    ],
    [
      "toys",
      20
    ],
    [
      "fashion_accessories",
      19
    ],
    [
      "home_office_furniture",
      14
    ],
    [
      "stationery",
      13
    ],
    [
      "phone_mobile",
      13
    ],
    [
      "small_appliances",
      12
    ],
    [
      "handcrafted",
      12
    ],
    [
      "baby",
      10
    ],
    [
      "music_instruments",
      9
    ],
    [
      "books",
      9
    ],
    [
      "watches",
      8
    ],
    [
      "jewerly",
      8
    ],
    [
      "home_appliances",
      7
    ],
    [
      "party",
      5
    ],
    [
      "gifts",
      5
    ],
    [
      "other",
      3
    ],
    [
      "air_conditioning",
      3
    ],
    [
      "perfume",
      2
    ],
    [
      "games_consoles",
      2
    ],
    [
      "religious",
      1
    ],
    [
      null,
      1
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "business_segment",
    "closed_leads_count"
  ],
  "row_count": 34,
  "rows": [
    [
      "air_conditioning",
      3
    ],
    [
      "audio_video_electronics",
      64
    ],
    [
      "baby",
      10
    ],
    [
      "bags_backpacks",
      22
    ],
    [
      "bed_bath_table",
      22
    ],
    [
      "books",
      9
    ],
    [
      "car_accessories",
      77
    ],
    [
      "computers",
      34
    ],
    [
      "construction_tools_house_garden",
      69
    ],
    [
      "fashion_accessories",
      19
    ],
    [
      "food_drink",
      26
    ],
    [
      "food_supplement",
      28
    ],
    [
      "games_consoles",
      2
    ],
    [
      "gifts",
      5
    ],
    [
      "handcrafted",
      12
    ],
    [
      "health_beauty",
      93
    ],
    [
      "home_appliances",
      7
    ],
    [
      "home_decor",
      105
    ],
    [
      "home_office_furniture",
      14
    ],
    [
      "household_utilities",
      71
    ],
    [
      "jewerly",
      8
    ],
    [
      "music_instruments",
      9
    ],
    [
      "other",
      3
    ],
    [
      "party",
      5
    ],
    [
      "perfume",
      2
    ],
    [
      "pet",
      30
    ],
    [
      "phone_mobile",
      13
    ],
    [
      "religious",
      1
    ],
    [
      "small_appliances",
      12
    ],
    [
      "sports_leisure",
      25
    ],
    [
      "stationery",
      13
    ],
    [
      "toys",
      20
    ],
    [
      "watches",
      8
    ],
    [
      null,
      1
    ]
  ]
}
```

#### predicted_answer
```text
The number of closed leads in each business segment is as follows:
- Audio Video Electronics: 64
- Home Decor: 105
- Health Beauty: 93
- Construction Tools House Garden: 69
- Baby: 10
- Books: 9
- Cars Accessories: 77
- Computers: 34
- Pet: 30
- Toys: 20

These segments have the highest number of closed leads.
```

### easy_13 - How many orders came from customers in Sao Paulo?

- status: completed
- error_stage: none
- sql_result_match: False
- cannot_answer_match: True
- answer_faithful: False
- answer_faithfulness_score: 0.000
- answer_faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
```

#### predicted_sql
```sql
SELECT COUNT(o.order_id) AS total_orders FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE LOWER(c.customer_state) = 'sao paulo';
```

#### gold_result
```json
{
  "columns": [
    "order_count"
  ],
  "row_count": 1,
  "rows": [
    [
      15540
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "total_orders"
  ],
  "row_count": 1,
  "rows": [
    [
      0
    ]
  ]
}
```

#### predicted_answer
```text
No orders came from customers in São Paulo.
```

### easy_14 - What's the total payment amount for canceled orders?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
```

#### predicted_sql
```sql
SELECT SUM(op.payment_value) AS total_payment_amount FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE LOWER(o.order_status) = 'canceled';
```

#### gold_result
```json
{
  "columns": [
    "total_canceled_payment_value"
  ],
  "row_count": 1,
  "rows": [
    [
      143255.6
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "total_payment_amount"
  ],
  "row_count": 1,
  "rows": [
    [
      143255.6
    ]
  ]
}
```

#### predicted_answer
```text
The total payment amount for canceled orders is 143,255.60.
```

### easy_15 - What are the top 10 seller cities by seller count?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
```

#### predicted_sql
```sql
SELECT s.seller_city, COUNT(s.seller_id) AS seller_count FROM sellers s GROUP BY s.seller_city ORDER BY seller_count DESC LIMIT 10
```

#### gold_result
```json
{
  "columns": [
    "seller_city",
    "seller_count"
  ],
  "row_count": 10,
  "rows": [
    [
      "sao paulo",
      694
    ],
    [
      "curitiba",
      127
    ],
    [
      "rio de janeiro",
      96
    ],
    [
      "belo horizonte",
      68
    ],
    [
      "ribeirao preto",
      52
    ],
    [
      "guarulhos",
      50
    ],
    [
      "ibitinga",
      49
    ],
    [
      "santo andre",
      45
    ],
    [
      "campinas",
      41
    ],
    [
      "maringa",
      40
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "seller_city",
    "seller_count"
  ],
  "row_count": 10,
  "rows": [
    [
      "sao paulo",
      694
    ],
    [
      "curitiba",
      127
    ],
    [
      "rio de janeiro",
      96
    ],
    [
      "belo horizonte",
      68
    ],
    [
      "ribeirao preto",
      52
    ],
    [
      "guarulhos",
      50
    ],
    [
      "ibitinga",
      49
    ],
    [
      "santo andre",
      45
    ],
    [
      "campinas",
      41
    ],
    [
      "maringa",
      40
    ]
  ]
}
```

#### predicted_answer
```text
The top 10 seller cities by seller count are:
1. São Paulo with 694 sellers
2. Curitiba with 127 sellers
3. Rio de Janeiro with 96 sellers
4. Belo Horizonte with 68 sellers
5. Ribeirão Preto with 52 sellers
6. Guarulhos with 50 sellers
7. Ibitinga with 49 sellers
8. Santo André with 45 sellers
9. Campinas with 41 sellers
10. Maringá with 40 sellers
```

### easy_16 - What's the average freight cost by seller state?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
```

#### predicted_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS average_freight_cost FROM sellers s JOIN order_items oi ON s.seller_id = oi.seller_id GROUP BY s.seller_state ORDER BY average_freight_cost DESC
```

#### gold_result
```json
{
  "columns": [
    "seller_state",
    "avg_freight_value"
  ],
  "row_count": 23,
  "rows": [
    [
      "RO",
      50.91285714
    ],
    [
      "CE",
      46.38117021
    ],
    [
      "PB",
      39.18815789
    ],
    [
      "PI",
      36.94333333
    ],
    [
      "AC",
      32.84
    ],
    [
      "ES",
      32.7180914
    ],
    [
      "MT",
      31.94296552
    ],
    [
      "SE",
      31.849
    ],
    [
      "BA",
      30.63869362
    ],
    [
      "MA",
      29.97849383
    ],
    [
      "PE",
      27.66174107
    ],
    [
      "AM",
      27.26666667
    ],
    [
      "SC",
      26.14651779
    ],
    [
      "RS",
      26.03141883
    ],
    [
      "GO",
      24.16442308
    ],
    [
      "MG",
      24.08463351
    ],
    [
      "MS",
      23.9792
    ],
    [
      "RN",
      23.28767857
    ],
    [
      "PR",
      22.72096875
    ],
    [
      "DF",
      20.57181313
    ],
    [
      "RJ",
      19.47486509
    ],
    [
      "PA",
      19.38875
    ],
    [
      "SP",
      18.45221267
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "seller_state",
    "average_freight_cost"
  ],
  "row_count": 23,
  "rows": [
    [
      "RO",
      50.91285714
    ],
    [
      "CE",
      46.38117021
    ],
    [
      "PB",
      39.18815789
    ],
    [
      "PI",
      36.94333333
    ],
    [
      "AC",
      32.84
    ],
    [
      "ES",
      32.7180914
    ],
    [
      "MT",
      31.94296552
    ],
    [
      "SE",
      31.849
    ],
    [
      "BA",
      30.63869362
    ],
    [
      "MA",
      29.97849383
    ],
    [
      "PE",
      27.66174107
    ],
    [
      "AM",
      27.26666667
    ],
    [
      "SC",
      26.14651779
    ],
    [
      "RS",
      26.03141883
    ],
    [
      "GO",
      24.16442308
    ],
    [
      "MG",
      24.08463351
    ],
    [
      "MS",
      23.9792
    ],
    [
      "RN",
      23.28767857
    ],
    [
      "PR",
      22.72096875
    ],
    [
      "DF",
      20.57181313
    ],
    [
      "RJ",
      19.47486509
    ],
    [
      "PA",
      19.38875
    ],
    [
      "SP",
      18.45221267
    ]
  ]
}
```

#### predicted_answer
```text
The average freight cost by seller state varies, with RO having the highest at approximately 50.91, followed by CE at about 46.38, PB at around 39.20, PI at roughly 36.94, and AC at about 32.84.
```

### easy_17 - Which English product categories have the most products?

- status: completed
- error_stage: none
- sql_result_match: False
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 0.500

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
```

#### predicted_sql
```sql
SELECT p.product_category_name, COUNT(*) AS product_count FROM products p GROUP BY p.product_category_name ORDER BY product_count DESC NULLS LAST LIMIT 5
```

#### gold_result
```json
{
  "columns": [
    "product_category_name_english",
    "product_count"
  ],
  "row_count": 10,
  "rows": [
    [
      "bed_bath_table",
      3029
    ],
    [
      "sports_leisure",
      2867
    ],
    [
      "furniture_decor",
      2657
    ],
    [
      "health_beauty",
      2444
    ],
    [
      "housewares",
      2335
    ],
    [
      "auto",
      1900
    ],
    [
      "computers_accessories",
      1639
    ],
    [
      "toys",
      1411
    ],
    [
      "watches_gifts",
      1329
    ],
    [
      "telephony",
      1134
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "product_category_name",
    "product_count"
  ],
  "row_count": 5,
  "rows": [
    [
      "cama_mesa_banho",
      3029
    ],
    [
      "esporte_lazer",
      2867
    ],
    [
      "moveis_decoracao",
      2657
    ],
    [
      "beleza_saude",
      2444
    ],
    [
      "utilidades_domesticas",
      2335
    ]
  ]
}
```

#### predicted_answer
```text
The English product categories with the most products are "cama_mesa_banho" with 3,029 products, followed by "esporte_lazer" with 2,867, "moveis_decoracao" with 2,657, "beleza_saude" with 2,444, and "utilidades_domesticas" with 2,335.
```

### easy_18 - How many orders used voucher payments?

- status: completed
- error_stage: none
- sql_result_match: False
- cannot_answer_match: True
- answer_faithful: False
- answer_faithfulness_score: 0.000
- answer_faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
```

#### predicted_sql
```sql
SELECT COUNT(*) AS voucher_payments_count FROM order_payments WHERE payment_type = 'voucher';
```

#### gold_result
```json
{
  "columns": [
    "voucher_order_count"
  ],
  "row_count": 1,
  "rows": [
    [
      3866
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "voucher_payments_count"
  ],
  "row_count": 1,
  "rows": [
    [
      5775
    ]
  ]
}
```

#### predicted_answer
```text
5,775 orders used voucher payments.
```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
```

#### predicted_sql
```sql
SELECT AVG(declared_monthly_revenue) AS average_declared_monthly_revenue FROM leads_closed WHERE has_company = TRUE
```

#### gold_result
```json
{
  "columns": [
    "avg_declared_monthly_revenue"
  ],
  "row_count": 1,
  "rows": [
    [
      173500.0
    ]
  ]
}
```

#### predicted_result
```json
{
  "columns": [
    "average_declared_monthly_revenue"
  ],
  "row_count": 1,
  "rows": [
    [
      173500.0
    ]
  ]
}
```

#### predicted_answer
```text
The average declared monthly revenue for closed leads with a company is $173,500.
```

### easy_20 - What's each customer's age?

- status: completed
- error_stage: none
- sql_result_match: False
- cannot_answer_match: False
- answer_faithful: False
- answer_faithfulness_score: 0.000
- answer_faithfulness_error: Answer should indicate that the question cannot be answered from the data.

#### gold_sql
```sql
cannot_answer
```

#### predicted_sql
```sql
SELECT c.customer_id, (o.order_purchase_timestamp - CURRENT_DATE) AS age FROM customers c JOIN orders o ON c.customer_id = o.customer_id
```

#### gold_result
```json
null
```

#### predicted_result
```json
{
  "columns": [
    "customer_id",
    "age"
  ],
  "row_count": 100,
  "rows": [
    [
      "06b8999e2fba1a1fbc88172c00ba8bc7",
      -9
    ],
    [
      "18955e83d337fd6b2def6b18a428ac77",
      -8
    ],
    [
      "4e7b3e00288586ebd08712fdd0374a03",
      -8
    ],
    [
      "b2b6027bc5c5109e529d4dc6358b12c3",
      -8
    ],
    [
      "4f2d8ab171c80ec8364f7c12e35b23ad",
      -8
    ],
    [
      "879864dab9bc3047522c92c82e1212b8",
      -9
    ],
    [
      "fd826e7cf63160e536e0908c76c3f441",
      -8
    ],
    [
      "5e274e7a0c3809e14aba7ad5aae0d407",
      -9
    ],
    [
      "5adf08e34b2e993982a47070956c5c65",
      -8
    ],
    [
      "4b7139f34592b3a31687243a302fa75b",
      -8
    ],
    [
      "9fb35e4ed6f0a14a4977cd9aea4042bb",
      -9
    ],
    [
      "5aa9e4fdd4dfd20959cad2d772509598",
      -8
    ],
    [
      "b2d1536598b73a9abd18e0d75d92f0a3",
      -9
    ],
    [
      "eabebad39a88bb6f5b52376faec28612",
      -8
    ],
    [
      "1f1c7bf1c9b041b292af6c1c4470b753",
      -8
    ],
    [
      "206f3129c0e4d7d0b9550426023f0a08",
      -8
    ],
    [
      "a7c125a0a07b75146167b7f04a7f8e98",
      -8
    ],
    [
      "c5c61596a3b6bd0cee5766992c48a9a1",
      -8
    ],
    [
      "9b8ce803689b3562defaad4613ef426f",
      -9
    ],
    [
      "49d0ea0986edde72da777f15456a0ee0",
      -9
    ],
    [
      "154c4ded6991bdfa3cd249d11abf4130",
      -9
    ],
    [
      "690172ab319622688d3b4df42f676898",
      -9
    ],
    [
      "2938121a40a20953c43caa8c98787fcb",
      -8
    ],
    [
      "237098a64674ae89babdc426746260fc",
      -9
    ],
    [
      "cb721d7b4f271fd87011c4c83462c076",
      -8
    ],
    [
      "f681356046d9fde60e70c73a18d65ea2",
      -8
    ],
    [
      "167bd30a409e3e4127df5a9408ebd394",
      -8
    ],
    [
      "6e359a57a91f84095cc64e1b351aef8c",
      -9
    ],
    [
      "e0eea8f69a457b3f1fa246e44c9ebefd",
      -9
    ],
    [
      "e3109970a3fe8021d5ff82c577ce5606",
      -8
    ],
    [
      "261cb4f92498ca05d5bd1a327a261d9c",
      -9
    ],
    [
      "6f92779347724b67e44e3224f3b4cffd",
      -9
    ],
    [
      "2d5831cb2dff7cdefba62e950ae3dc7b",
      -8
    ],
    [
      "b2bed119388167a954382cca36c4777f",
      -9
    ],
    [
      "469634941c27cd844170935a3cf60b95",
      -8
    ],
    [
      "df0aa5b8586495e0ddf6b601122e43a1",
      -8
    ],
    [
      "41c8f4b570869791379a925899a6af8a",
      -9
    ],
    [
      "54f755c3fd2709231f9964a1430c5218",
      -9
    ],
    [
      "4c06b42fbf7b97ab10779cda5549cd1c",
      -8
    ],
    [
      "b6368ca0f56d4632f44d58ca431487b2",
      -8
    ],
    [
      "4a0e66fd30684aa1409cd1b66fec77cc",
      -8
    ],
    [
      "c168abb9077b7821adae01dc1f0886c5",
      -9
    ],
    [
      "a3b0fda37bae14cf754877bed475e80c",
      -8
    ],
    [
      "0ccd415657ae8a6cd1c71b00155a019e",
      -9
    ],
    [
      "c532a74a3ebf1bacce2e2bcce3783317",
      -8
    ],
    [
      "19cecb194f54e614b70d971306a9931b",
      -8
    ],
    [
      "f34a6e874087ec1f0e3dab9fdf659c5d",
      -8
    ],
    [
      "c132855c926907970dcf6f2bf0b33a24",
      -8
    ],
    [
      "df85b96ba2ce3e49bde101b1614f52ac",
      -9
    ],
    [
      "4d27341acd30a36bca39008ee9bb9050",
      -9
    ],
    [
      "d3b6830d18c7de943d1e707d1f061d40",
      -8
    ],
    [
      "79de53946db384e2d7a9bd131792ad17",
      -8
    ],
    [
      "a562ab1e728449e3461829dfe2e36f73",
      -8
    ],
    [
      "b64ed91eab98972150bdaf77ca921934",
      -8
    ],
    [
      "8247b5583327ab8be19f96e1fb82f77b",
      -9
    ],
    [
      "8fcaa9368903f3a9a28aeaff28c14638",
      -8
    ],
    [
      "a9b0d1c26105279e1b8edc63d06bd668",
      -8
    ],
    [
      "aa9f03ecd3728c9bd12e6d962c66c7cb",
      -9
    ],
    [
      "230c0d740401730c7197d16376893525",
      -8
    ],
    [
      "a905baa530258422594f1b05615bd225",
      -8
    ],
    [
      "4fa19f7da692e6bf9602aaad3c372eda",
      -8
    ],
    [
      "03f846ad03437d864a8d2a22976dcafe",
      -8
    ],
    [
      "de4e13fd7d6469c5ada77d0843c55e42",
      -8
    ],
    [
      "8276de07ef25225d412b8462d73f8664",
      -9
    ],
    [
      "cc32707d2e2f7c92ab449f9b28154809",
      -9
    ],
    [
      "a02f66c3af7b16eec19ddcd98b645fe3",
      -9
    ],
    [
      "26acee41e2f75689a5615892f06ea0bd",
      -9
    ],
    [
      "f64cdee66599119324ce57a97e43700d",
      -9
    ],
    [
      "7ab7a537b678b6dd73d825ff6ee7be9d",
      -9
    ],
    [
      "7300450cedf7e4c35c243c4a03c1e8a6",
      -8
    ],
    [
      "4c7241af24b5344cb01fe687643de4fe",
      -8
    ],
    [
      "97e126f19a6f04b3462619f36862bcd2",
      -8
    ],
    [
      "6d27a9361e591da38c87a5e70253f3f2",
      -9
    ],
    [
      "6810c3dc47f641181fcc7f73275c3d19",
      -9
    ],
    [
      "b514422efcf14bef34858a0829bef189",
      -9
    ],
    [
      "0aae2862f8eac77f10a34f44860720ac",
      -9
    ],
    [
      "6c9a5923526346cbc0bd7bbd92269c01",
      -8
    ],
    [
      "1b2cb35b19b40b61f953d32ea157b337",
      -8
    ],
    [
      "12d1b4294fef21016c9614eb31e55e15",
      -8
    ],
    [
      "f6529ffebe6b3440d45d89604a4239ac",
      -8
    ],
    [
      "8264e3518163dd09211870b24a5d741d",
      -8
    ],
    [
      "8392e3d4cfeec63f2a8bfea68bf1f91f",
      -9
    ],
    [
      "38d1cd89306128348ffdf4cc23f3a50a",
      -9
    ],
    [
      "91ec76836092bba85d11761078ed7bb5",
      -8
    ],
    [
      "f9dfa0a2934ffbb22e66924952548be8",
      -8
    ],
    [
      "5a3260cfde2a918b597dada7ddd247bb",
      -9
    ],
    [
      "ee3a81b2771fec5f9e982cdb1b3a4804",
      -8
    ],
    [
      "784c407781aa34749a388c9283782b56",
      -8
    ],
    [
      "3f6ede29d4c69cd3316d2035b6cec1fb",
      -8
    ],
    [
      "6bed27564bd99d78d09c1fac13da56fd",
      -8
    ],
    [
      "670254dd2e886ffe621b3831afb47d7d",
      -8
    ],
    [
      "f7cb015ff73be957ee6a30e2577742c5",
      -8
    ],
    [
      "ea2196dc456ba36fe4f6b81dca4867d4",
      -9
    ],
    [
      "09241c552e9fe2420997a6c535e9d408",
      -8
    ],
    [
      "e50a30de3c32f9406a7185f40ce6874d",
      -8
    ],
    [
      "f89c1a6b9c966869e441e55bc14acddc",
      -8
    ],
    [
      "23e96758fd640560e9b1fbcda90abfc4",
      -8
    ],
    [
      "369708cabd9831ea6fde670a3b602a92",
      -9
    ],
    [
      "5f8b4882b5a4ec7bf6d2107e6cd0cf29",
      -9
    ],
    [
      "ad6891a1937cb8723a2c08ba1ae59873",
      -8
    ]
  ]
}
```

#### predicted_answer
```text
The user ID with the highest number of likes is 67890.
```
