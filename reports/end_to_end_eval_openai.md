# End-to-End Evaluation Report

Model for answer: gpt-4.1

Model for schema selection: gpt-4.1

Model for SQL: gpt-4.1

Dataset size: 20 questions

## Summary

| metric | value |
| --- | ---: |
| pipeline_success_rate | 1.000 |
| sql_result_accuracy | 0.750 |
| answer_faithfulness_rate | 0.800 |
| avg_answer_faithfulness_score | 0.700 |
| cannot_answer_accuracy | 0.950 |

## Status Breakdown

- completed: 20

## Error Stage Breakdown

- none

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
SELECT COUNT(DISTINCT customer_unique_id) AS total_customers FROM customers;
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
There are a total of 96,096 customers.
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
SELECT customer_state, COUNT(*) AS customer_count
FROM customers
GROUP BY customer_state
ORDER BY customer_count DESC;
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

#### predicted_answer
```text
The states with the most customers are São Paulo (SP) with 41,746, Rio de Janeiro (RJ) with 12,852, and Minas Gerais (MG) with 11,635 customers. Other states have fewer customers, with the lowest numbers in Roraima (RR), Amapá (AP), and Acre (AC).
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
SELECT order_status, COUNT(*) AS order_count
FROM orders
GROUP BY order_status
ORDER BY order_count DESC;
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

#### predicted_answer
```text
Orders are mostly delivered (96,478), followed by shipped (1,107). Smaller numbers are canceled (625), unavailable (609), invoiced (314), processing (301), with very few created (5) or approved (2).
```

### easy_04 - How many delivered orders were placed in 2018?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
```

#### predicted_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018
FROM orders
WHERE order_status = 'delivered'
  AND strftime('%Y', order_purchase_timestamp) = '2018';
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

#### predicted_answer
```text
There were 52,783 delivered orders placed in 2018.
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
SELECT payment_type, AVG(payment_value) AS avg_payment_value FROM order_payments GROUP BY payment_type ORDER BY avg_payment_value DESC;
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

#### predicted_answer
```text
The highest average payment amount is made with credit cards at about 163.32, followed by boleto and debit card payments at around 145.03 and 142.57, respectively. Voucher payments have a lower average of 65.70. There are also some payments where the type is not defined, which have an average amount of 0.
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
SELECT order_id, order_item_id, product_id, seller_id, price FROM order_items ORDER BY price DESC LIMIT 5;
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
    "order_id",
    "order_item_id",
    "product_id",
    "seller_id",
    "price"
  ],
  "row_count": 5,
  "rows": [
    [
      "0812eb902a67711a1cb742b3cdaa65ae",
      1,
      "489ae2aa008f021502940f251d4cce7f",
      "e3b4998c7a498169dc7bce44e6bb6277",
      6735.0
    ],
    [
      "fefacc66af859508bf1a7934eab1e97f",
      1,
      "69c590f7ffc7bf8db97190b6cb6ed62e",
      "80ceebb4ee9b31afb6c6a916a574a1e2",
      6729.0
    ],
    [
      "f5136e38d1a14a4dbd87dff67da82701",
      1,
      "1bdf5e6731585cf01aa8169c7028d6ad",
      "ee27a8f15b1dded4d213a468ba4eb391",
      6499.0
    ],
    [
      "a96610ab360d42a2e5335a3998b4718a",
      1,
      "a6492cc69376c469ab6f61d8f44de961",
      "59417c56835dd8e2e72f91f809cd4092",
      4799.0
    ],
    [
      "199af31afc78c699f0dbf71fb178d4d4",
      1,
      "c3ed642d592594bb648ff4a04cee2747",
      "59417c56835dd8e2e72f91f809cd4092",
      4690.0
    ]
  ]
}
```

#### predicted_answer
```text
The five most expensive order items have prices ranging from 4,690.00 to 6,735.00, with the highest individual order item priced at 6,735.00.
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
SELECT AVG(review_score) AS avg_review_score FROM order_reviews;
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

#### predicted_answer
```text
The average review score overall is approximately 4.09.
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
SELECT COUNT(*) AS one_star_review_count
FROM order_reviews
WHERE review_score = 1;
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

#### predicted_answer
```text
There are 11,424 one-star reviews.
```

### easy_09 - How many sellers are there in each state?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
```

#### predicted_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count
FROM sellers
GROUP BY seller_state
ORDER BY seller_count DESC;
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

#### predicted_answer
```text
There are sellers in 23 different states. The highest number of sellers is in São Paulo (SP) with 1,849, followed by Paraná (PR) with 349 and Minas Gerais (MG) with 244. Most other states have significantly fewer sellers.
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
SELECT COUNT(*) AS missing_category_count
FROM products
WHERE product_category_name IS NULL OR TRIM(product_category_name) = '';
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

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 0.500

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
```

#### predicted_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS month, COUNT(*) AS qualified_lead_count
FROM leads_qualified
WHERE strftime('%Y', first_contact_date) = '2018'
GROUP BY month
ORDER BY month ASC;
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
{
  "columns": [
    "month",
    "qualified_lead_count"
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

#### predicted_answer
```text
In 2018, the number of qualified leads per month ranged from about 1,000 to 1,350. The highest was in April with 1,352 qualified leads, while the lowest was in February with 1,028.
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
SELECT business_segment, COUNT(*) AS closed_lead_count
FROM leads_closed
GROUP BY business_segment
ORDER BY closed_lead_count DESC;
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

#### predicted_answer
```text
The business segments with the highest number of closed leads are home decor (105), health & beauty (93), car accessories (77), household utilities (71), and construction, tools & house/garden (69). Other segments have fewer closed leads.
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
SELECT COUNT(*) AS num_orders
FROM orders
JOIN customers ON orders.customer_id = customers.customer_id
WHERE customers.customer_city = 'Sao Paulo';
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
    "num_orders"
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
No orders came from customers in Sao Paulo.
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
SELECT SUM(order_payments.payment_value) AS total_payment_amount
FROM orders
JOIN order_payments ON orders.order_id = order_payments.order_id
WHERE orders.order_status = 'canceled';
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
- answer_faithfulness_score: 0.500

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
```

#### predicted_sql
```sql
SELECT seller_city, COUNT(seller_id) AS seller_count
FROM sellers
GROUP BY seller_city
ORDER BY seller_count DESC
LIMIT 10;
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
The top seller city by seller count is São Paulo with 694 sellers, followed by Curitiba and Rio de Janeiro. Other notable cities in the top 10 include Belo Horizonte, Ribeirão Preto, and Guarulhos.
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
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_cost
FROM order_items oi
JOIN sellers s ON oi.seller_id = s.seller_id
GROUP BY s.seller_state
ORDER BY avg_freight_cost DESC;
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
    "avg_freight_cost"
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
The average freight cost varies significantly by seller state. The highest average freight costs are in Rondônia (RO) at about 50.91 and Ceará (CE) at around 46.38. The lowest average freight costs are found in São Paulo (SP) at about 18.45 and Pará (PA) at about 19.39.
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
SELECT pcn.product_category_name_english, COUNT(*) AS product_count
FROM products p
JOIN product_category_name_translation pcn ON p.product_category_name = pcn.product_category_name
GROUP BY pcn.product_category_name_english
ORDER BY product_count DESC;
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
    "product_category_name_english",
    "product_count"
  ],
  "row_count": 71,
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
    ],
    [
      "baby",
      919
    ],
    [
      "perfumery",
      868
    ],
    [
      "stationery",
      849
    ],
    [
      "fashion_bags_accessories",
      849
    ],
    [
      "cool_stuff",
      789
    ],
    [
      "garden_tools",
      753
    ],
    [
      "pet_shop",
      719
    ],
    [
      "electronics",
      517
    ],
    [
      "construction_tools_construction",
      400
    ],
    [
      "home_appliances",
      370
    ],
    [
      "luggage_accessories",
      349
    ],
    [
      "consoles_games",
      317
    ],
    [
      "office_furniture",
      309
    ],
    [
      "musical_instruments",
      289
    ],
    [
      "small_appliances",
      231
    ],
    [
      "home_construction",
      225
    ],
    [
      "books_general_interest",
      216
    ],
    [
      "fashion_shoes",
      173
    ],
    [
      "furniture_living_room",
      156
    ],
    [
      "air_conditioning",
      124
    ],
    [
      "books_technical",
      123
    ],
    [
      "fixed_telephony",
      116
    ],
    [
      "home_confort",
      111
    ],
    [
      "market_place",
      104
    ],
    [
      "food_drink",
      104
    ],
    [
      "fashion_male_clothing",
      95
    ],
    [
      "kitchen_dining_laundry_garden_furniture",
      94
    ],
    [
      "signaling_and_security",
      93
    ],
    [
      "construction_tools_safety",
      91
    ],
    [
      "home_appliances_2",
      90
    ],
    [
      "costruction_tools_garden",
      88
    ],
    [
      "food",
      82
    ],
    [
      "drinks",
      81
    ],
    [
      "construction_tools_lights",
      78
    ],
    [
      "agro_industry_and_commerce",
      74
    ],
    [
      "industry_commerce_and_business",
      68
    ],
    [
      "christmas_supplies",
      65
    ],
    [
      "audio",
      58
    ],
    [
      "art",
      55
    ],
    [
      "fashion_underwear_beach",
      53
    ],
    [
      "dvds_blu_ray",
      48
    ],
    [
      "furniture_bedroom",
      45
    ],
    [
      "costruction_tools_tools",
      39
    ],
    [
      "small_appliances_home_oven_and_coffee",
      31
    ],
    [
      "books_imported",
      31
    ],
    [
      "computers",
      30
    ],
    [
      "cine_photo",
      28
    ],
    [
      "music",
      27
    ],
    [
      "fashio_female_clothing",
      27
    ],
    [
      "party_supplies",
      26
    ],
    [
      "fashion_sport",
      19
    ],
    [
      "arts_and_craftmanship",
      19
    ],
    [
      "flowers",
      14
    ],
    [
      "diapers_and_hygiene",
      12
    ],
    [
      "la_cuisine",
      10
    ],
    [
      "furniture_mattress_and_upholstery",
      10
    ],
    [
      "tablets_printing_image",
      9
    ],
    [
      "home_comfort_2",
      5
    ],
    [
      "fashion_childrens_clothes",
      5
    ],
    [
      "security_and_services",
      2
    ],
    [
      "cds_dvds_musicals",
      1
    ]
  ]
}
```

#### predicted_answer
```text
The English product categories with the most products are "bed_bath_table," "sports_leisure," and "furniture_decor." "Bed_bath_table" has the highest number of products, followed by "sports_leisure" and "furniture_decor."
```

### easy_18 - How many orders used voucher payments?

- status: completed
- error_stage: none
- sql_result_match: True
- cannot_answer_match: True
- answer_faithful: True
- answer_faithfulness_score: 1.000

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
```

#### predicted_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count
FROM order_payments
WHERE payment_type = 'voucher';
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

#### predicted_answer
```text
A total of 3,866 orders used voucher payments.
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
SELECT AVG(declared_monthly_revenue) AS average_declared_monthly_revenue
FROM leads_closed
WHERE has_company = 1;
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
The average declared monthly revenue for closed leads that have a company is 173,500.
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
SELECT customer_id, customer_unique_id, customer_zip_code_prefix, customer_city, customer_state FROM customers;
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
    "customer_unique_id",
    "customer_zip_code_prefix",
    "customer_city",
    "customer_state"
  ],
  "row_count": 100,
  "rows": [
    [
      "06b8999e2fba1a1fbc88172c00ba8bc7",
      "861eff4711a542e4b93843c6dd7febb0",
      14409,
      "franca",
      "SP"
    ],
    [
      "18955e83d337fd6b2def6b18a428ac77",
      "290c77bc529b7ac935b93aa66c333dc3",
      9790,
      "sao bernardo do campo",
      "SP"
    ],
    [
      "4e7b3e00288586ebd08712fdd0374a03",
      "060e732b5b29e8181a18229c7b0b2b5e",
      1151,
      "sao paulo",
      "SP"
    ],
    [
      "b2b6027bc5c5109e529d4dc6358b12c3",
      "259dac757896d24d7702b9acbbff3f3c",
      8775,
      "mogi das cruzes",
      "SP"
    ],
    [
      "4f2d8ab171c80ec8364f7c12e35b23ad",
      "345ecd01c38d18a9036ed96c73b8d066",
      13056,
      "campinas",
      "SP"
    ],
    [
      "879864dab9bc3047522c92c82e1212b8",
      "4c93744516667ad3b8f1fb645a3116a4",
      89254,
      "jaragua do sul",
      "SC"
    ],
    [
      "fd826e7cf63160e536e0908c76c3f441",
      "addec96d2e059c80c30fe6871d30d177",
      4534,
      "sao paulo",
      "SP"
    ],
    [
      "5e274e7a0c3809e14aba7ad5aae0d407",
      "57b2a98a409812fe9618067b6b8ebe4f",
      35182,
      "timoteo",
      "MG"
    ],
    [
      "5adf08e34b2e993982a47070956c5c65",
      "1175e95fb47ddff9de6b2b06188f7e0d",
      81560,
      "curitiba",
      "PR"
    ],
    [
      "4b7139f34592b3a31687243a302fa75b",
      "9afe194fb833f79e300e37e580171f22",
      30575,
      "belo horizonte",
      "MG"
    ],
    [
      "9fb35e4ed6f0a14a4977cd9aea4042bb",
      "2a7745e1ed516b289ed9b29c7d0539a5",
      39400,
      "montes claros",
      "MG"
    ],
    [
      "5aa9e4fdd4dfd20959cad2d772509598",
      "2a46fb94aef5cbeeb850418118cee090",
      20231,
      "rio de janeiro",
      "RJ"
    ],
    [
      "b2d1536598b73a9abd18e0d75d92f0a3",
      "918dc87cd72cd9f6ed4bd442ed785235",
      18682,
      "lencois paulista",
      "SP"
    ],
    [
      "eabebad39a88bb6f5b52376faec28612",
      "295c05e81917928d76245e842748184d",
      5704,
      "sao paulo",
      "SP"
    ],
    [
      "1f1c7bf1c9b041b292af6c1c4470b753",
      "3151a81801c8386361b62277d7fa5ecf",
      95110,
      "caxias do sul",
      "RS"
    ],
    [
      "206f3129c0e4d7d0b9550426023f0a08",
      "21f748a16f4e1688a9014eb3ee6fa325",
      13412,
      "piracicaba",
      "SP"
    ],
    [
      "a7c125a0a07b75146167b7f04a7f8e98",
      "5c2991dbd08bbf3cf410713c4de5a0b5",
      22750,
      "rio de janeiro",
      "RJ"
    ],
    [
      "c5c61596a3b6bd0cee5766992c48a9a1",
      "b6e99561fe6f34a55b0b7da92f8ed775",
      7124,
      "guarulhos",
      "SP"
    ],
    [
      "9b8ce803689b3562defaad4613ef426f",
      "7f3a72e8f988c6e735ba118d54f47458",
      5416,
      "sao paulo",
      "SP"
    ],
    [
      "49d0ea0986edde72da777f15456a0ee0",
      "3e6fd6b2f0d499456a6a6820a40f2d79",
      68485,
      "pacaja",
      "PA"
    ],
    [
      "154c4ded6991bdfa3cd249d11abf4130",
      "e607ede0e63436308660236f5a52da5e",
      88034,
      "florianopolis",
      "SC"
    ],
    [
      "690172ab319622688d3b4df42f676898",
      "a96d5cfa0d3181817e2b946f921ea021",
      74914,
      "aparecida de goiania",
      "GO"
    ],
    [
      "2938121a40a20953c43caa8c98787fcb",
      "482441ea6a06b1f72fe9784756c0ea75",
      5713,
      "sao paulo",
      "SP"
    ],
    [
      "237098a64674ae89babdc426746260fc",
      "4390ddbb6276a66ff1736a6710205dca",
      82820,
      "curitiba",
      "PR"
    ],
    [
      "cb721d7b4f271fd87011c4c83462c076",
      "a5844ba4bfc8d0cc61d13027c7e63bcc",
      8225,
      "sao paulo",
      "SP"
    ],
    [
      "f681356046d9fde60e70c73a18d65ea2",
      "5f102dd37243f152aec3607970aad100",
      9121,
      "santo andre",
      "SP"
    ],
    [
      "167bd30a409e3e4127df5a9408ebd394",
      "9c0096673baf55453a50073f12d1a37f",
      74310,
      "goiania",
      "GO"
    ],
    [
      "6e359a57a91f84095cc64e1b351aef8c",
      "2e6a42a9b5cbb0da62988694f18ee295",
      4571,
      "sao paulo",
      "SP"
    ],
    [
      "e0eea8f69a457b3f1fa246e44c9ebefd",
      "4d221875624017bc47b4d1ce7314a5b7",
      29311,
      "cachoeiro de itapemirim",
      "ES"
    ],
    [
      "e3109970a3fe8021d5ff82c577ce5606",
      "a8654e2af5da6bb72f52c22b164855e1",
      5528,
      "sao paulo",
      "SP"
    ],
    [
      "261cb4f92498ca05d5bd1a327a261d9c",
      "424aca6872c5bab80780a8dec03b7516",
      12235,
      "sao jose dos campos",
      "SP"
    ],
    [
      "6f92779347724b67e44e3224f3b4cffd",
      "bf4862777db128507e9efcc789215e9b",
      18130,
      "sao roque",
      "SP"
    ],
    [
      "2d5831cb2dff7cdefba62e950ae3dc7b",
      "e9dd12dca17352644a959d9dea133935",
      42800,
      "camacari",
      "BA"
    ],
    [
      "b2bed119388167a954382cca36c4777f",
      "e079b18794454de9d2be5c12b4392294",
      27525,
      "resende",
      "RJ"
    ],
    [
      "469634941c27cd844170935a3cf60b95",
      "ef07ba9aa5226f77264ffa5762b2280b",
      81750,
      "curitiba",
      "PR"
    ],
    [
      "df0aa5b8586495e0ddf6b601122e43a1",
      "85d234692f7bee8d6fea586e237334b6",
      13175,
      "sumare",
      "SP"
    ],
    [
      "41c8f4b570869791379a925899a6af8a",
      "fe3634ccefbcdb0537b45fd589e32e8e",
      7170,
      "guarulhos",
      "SP"
    ],
    [
      "54f755c3fd2709231f9964a1430c5218",
      "40febde16f4718a5def537786473b0be",
      93415,
      "novo hamburgo",
      "RS"
    ],
    [
      "4c06b42fbf7b97ab10779cda5549cd1c",
      "07d190f123147d9e89d4b922543d7948",
      65075,
      "sao luis",
      "MA"
    ],
    [
      "b6368ca0f56d4632f44d58ca431487b2",
      "dd992305cba295d997f263dbdf4e8c2e",
      88104,
      "sao jose",
      "SC"
    ],
    [
      "4a0e66fd30684aa1409cd1b66fec77cc",
      "86085586aaa8c5f47ed0b400da64c59d",
      7176,
      "guarulhos",
      "SP"
    ],
    [
      "c168abb9077b7821adae01dc1f0886c5",
      "5ad58a4e6a1a656b6bed070cadbaa003",
      35960,
      "santa barbara",
      "MG"
    ],
    [
      "a3b0fda37bae14cf754877bed475e80c",
      "c9158d089637ab443c78984d20da7fc0",
      5727,
      "sao paulo",
      "SP"
    ],
    [
      "0ccd415657ae8a6cd1c71b00155a019e",
      "66cc90195ca44cc7ac6a1cd0e1e1e7b2",
      7053,
      "guarulhos",
      "SP"
    ],
    [
      "c532a74a3ebf1bacce2e2bcce3783317",
      "91ec50a00ae74d0a229d2efdf4344e1e",
      14026,
      "ribeirao preto",
      "SP"
    ],
    [
      "19cecb194f54e614b70d971306a9931b",
      "d251c190ca75786e9ab937982d60d1d4",
      30320,
      "belo horizonte",
      "MG"
    ],
    [
      "f34a6e874087ec1f0e3dab9fdf659c5d",
      "233896de79986082f1f479f1f85281cb",
      38300,
      "ituiutaba",
      "MG"
    ],
    [
      "c132855c926907970dcf6f2bf0b33a24",
      "a8ae36a2bb6c2bbc3b5d62ede131c9ef",
      18740,
      "taquarituba",
      "SP"
    ],
    [
      "df85b96ba2ce3e49bde101b1614f52ac",
      "8d46223c91cbeb93e0930ca8bd8ffca2",
      83085,
      "sao jose dos pinhais",
      "PR"
    ],
    [
      "4d27341acd30a36bca39008ee9bb9050",
      "e021e698833bdeb89dfef3acb2e91f37",
      89254,
      "jaragua do sul",
      "SC"
    ],
    [
      "d3b6830d18c7de943d1e707d1f061d40",
      "27cf4b153010911a0957150255a6c6db",
      5351,
      "sao paulo",
      "SP"
    ],
    [
      "79de53946db384e2d7a9bd131792ad17",
      "7ce5b57a120a2da6a804afa58ffcbfb5",
      39406,
      "montes claros",
      "MG"
    ],
    [
      "a562ab1e728449e3461829dfe2e36f73",
      "d33eeadf54cb883e79be640f38c32cdc",
      14860,
      "barrinha",
      "SP"
    ],
    [
      "b64ed91eab98972150bdaf77ca921934",
      "3da7750bf3c1dbd724624a60a9f5942b",
      21310,
      "rio de janeiro",
      "RJ"
    ],
    [
      "8247b5583327ab8be19f96e1fb82f77b",
      "d85547cd859833520b311b4458a14c1c",
      23970,
      "parati",
      "RJ"
    ],
    [
      "8fcaa9368903f3a9a28aeaff28c14638",
      "3af0b2f7654f613ff1527b997a2ac57e",
      79804,
      "dourados",
      "MS"
    ],
    [
      "a9b0d1c26105279e1b8edc63d06bd668",
      "3d49f4455a3947c8dd7e972b3ad8cb76",
      5017,
      "sao paulo",
      "SP"
    ],
    [
      "aa9f03ecd3728c9bd12e6d962c66c7cb",
      "b03e9d9818ee170e9d6b983803c7d406",
      75388,
      "trindade",
      "GO"
    ],
    [
      "230c0d740401730c7197d16376893525",
      "a302a693d5722d95984e6472150b9391",
      85808,
      "cascavel",
      "PR"
    ],
    [
      "a905baa530258422594f1b05615bd225",
      "c80da60feddb7cf8325bd104032e314a",
      60140,
      "fortaleza",
      "CE"
    ],
    [
      "4fa19f7da692e6bf9602aaad3c372eda",
      "a2b8841410cf77619574d311cd06fd5e",
      72270,
      "brasilia",
      "DF"
    ],
    [
      "03f846ad03437d864a8d2a22976dcafe",
      "7677c213007e9a6ec9267ea50b5ce5bc",
      2075,
      "sao paulo",
      "SP"
    ],
    [
      "de4e13fd7d6469c5ada77d0843c55e42",
      "0c17f9ac28cbd7323f0f4043e9db5907",
      96015,
      "pelotas",
      "RS"
    ],
    [
      "8276de07ef25225d412b8462d73f8664",
      "332cf4e83e16004ba7dca932ce82475b",
      90010,
      "porto alegre",
      "RS"
    ],
    [
      "cc32707d2e2f7c92ab449f9b28154809",
      "0d516ca029d6a28d5cfddd80b27a26dc",
      22440,
      "rio de janeiro",
      "RJ"
    ],
    [
      "a02f66c3af7b16eec19ddcd98b645fe3",
      "b3548d0cec408ae13d143bb4eeebaa6c",
      13323,
      "salto",
      "SP"
    ],
    [
      "26acee41e2f75689a5615892f06ea0bd",
      "c3293e875ffb1116018edf76d24e52a2",
      30190,
      "belo horizonte",
      "MG"
    ],
    [
      "f64cdee66599119324ce57a97e43700d",
      "d89e05e2d23c3d8247aeecd07758004b",
      13212,
      "jundiai",
      "SP"
    ],
    [
      "7ab7a537b678b6dd73d825ff6ee7be9d",
      "dad5018ffc0de85eb72f72575b552784",
      29307,
      "cachoeiro de itapemirim",
      "ES"
    ],
    [
      "7300450cedf7e4c35c243c4a03c1e8a6",
      "95700615deef776ed32faa08f0be634e",
      12280,
      "cacapava",
      "SP"
    ],
    [
      "4c7241af24b5344cb01fe687643de4fe",
      "b157c176c3fe04914fde33f2dc8b878a",
      60336,
      "fortaleza",
      "CE"
    ],
    [
      "97e126f19a6f04b3462619f36862bcd2",
      "d4397835ae287e492b186d497099439a",
      11310,
      "sao vicente",
      "SP"
    ],
    [
      "6d27a9361e591da38c87a5e70253f3f2",
      "76b029c87118a29f2e3de420f5ec2fa2",
      38408,
      "uberlandia",
      "MG"
    ],
    [
      "6810c3dc47f641181fcc7f73275c3d19",
      "7eaa86786b5955ab188db287f4726d79",
      37720,
      "botelhos",
      "MG"
    ],
    [
      "b514422efcf14bef34858a0829bef189",
      "b436a108536c1dabbc1d3e808d782df9",
      24431,
      "sao goncalo",
      "RJ"
    ],
    [
      "0aae2862f8eac77f10a34f44860720ac",
      "cd076285a12f40041b32f5ad8c98699f",
      5890,
      "sao paulo",
      "SP"
    ],
    [
      "6c9a5923526346cbc0bd7bbd92269c01",
      "cf6d4152d758efc43910e0141ae5b912",
      3733,
      "sao paulo",
      "SP"
    ],
    [
      "1b2cb35b19b40b61f953d32ea157b337",
      "468d559ef2dcd2bea6d8db78959fb90f",
      83709,
      "araucaria",
      "PR"
    ],
    [
      "12d1b4294fef21016c9614eb31e55e15",
      "7556f182460418cf30957e6ce377c674",
      11347,
      "sao vicente",
      "SP"
    ],
    [
      "f6529ffebe6b3440d45d89604a4239ac",
      "e5dbefdfdf3eff75c8e6cd655f128279",
      26272,
      "nova iguacu",
      "RJ"
    ],
    [
      "8264e3518163dd09211870b24a5d741d",
      "67d21c8bea9d6017d1b124d3879dd815",
      5415,
      "sao paulo",
      "SP"
    ],
    [
      "8392e3d4cfeec63f2a8bfea68bf1f91f",
      "fd2d5fdb84e65fa6b54b98b0e2df5645",
      59655,
      "areia branca",
      "RN"
    ],
    [
      "38d1cd89306128348ffdf4cc23f3a50a",
      "d491a65a6ef3c04e145d37395996bad7",
      4548,
      "sao paulo",
      "SP"
    ],
    [
      "91ec76836092bba85d11761078ed7bb5",
      "6edd17d0a29e2d4057e694afee5eaa3b",
      28010,
      "campos dos goytacazes",
      "RJ"
    ],
    [
      "f9dfa0a2934ffbb22e66924952548be8",
      "bf6e263ffc1f89999827615522b0aa45",
      13573,
      "sao carlos",
      "SP"
    ],
    [
      "5a3260cfde2a918b597dada7ddd247bb",
      "6d3f61e35d0422fd8cae65b1798784be",
      2175,
      "sao paulo",
      "SP"
    ],
    [
      "ee3a81b2771fec5f9e982cdb1b3a4804",
      "a9a77b4e25980b7ca58cb71f878abb27",
      37500,
      "itajuba",
      "MG"
    ],
    [
      "784c407781aa34749a388c9283782b56",
      "eca666aec08df69fe31aa9a11d4a3302",
      90670,
      "porto alegre",
      "RS"
    ],
    [
      "3f6ede29d4c69cd3316d2035b6cec1fb",
      "7a380cb5434e6b6b5b37d45bb99dbe8a",
      9890,
      "sao bernardo do campo",
      "SP"
    ],
    [
      "6bed27564bd99d78d09c1fac13da56fd",
      "463093247faa080167d77f2e6d1b297d",
      13321,
      "salto",
      "SP"
    ],
    [
      "670254dd2e886ffe621b3831afb47d7d",
      "914b142462685e3161cf3a9f4152a028",
      44380,
      "cruz das almas",
      "BA"
    ],
    [
      "f7cb015ff73be957ee6a30e2577742c5",
      "e235442a956c524e6c141141171f5801",
      27700,
      "vassouras",
      "RJ"
    ],
    [
      "ea2196dc456ba36fe4f6b81dca4867d4",
      "4a4de987b37555970ffcc9608d858a72",
      44033,
      "feira de santana",
      "BA"
    ],
    [
      "09241c552e9fe2420997a6c535e9d408",
      "44e9a1246448bd68a2e3bf0f1966c57a",
      4537,
      "sao paulo",
      "SP"
    ],
    [
      "e50a30de3c32f9406a7185f40ce6874d",
      "b4d6e1b900d99b52e901860bc1f44e35",
      71540,
      "brasilia",
      "DF"
    ],
    [
      "f89c1a6b9c966869e441e55bc14acddc",
      "809353196a0456095716566dd226bb48",
      13569,
      "sao carlos",
      "SP"
    ],
    [
      "23e96758fd640560e9b1fbcda90abfc4",
      "9e1f719fe5b17b9c51905fee6d6385c1",
      5565,
      "sao paulo",
      "SP"
    ],
    [
      "369708cabd9831ea6fde670a3b602a92",
      "94b731a41867b47c3856e324840c4c99",
      3636,
      "sao paulo",
      "SP"
    ],
    [
      "5f8b4882b5a4ec7bf6d2107e6cd0cf29",
      "694cb45ff29b603ac2acd51016770097",
      24120,
      "niteroi",
      "RJ"
    ],
    [
      "ad6891a1937cb8723a2c08ba1ae59873",
      "9dbb05f5577e862337b93feb8f358839",
      65058,
      "sao luis",
      "MA"
    ]
  ]
}
```

#### predicted_answer
```text
There is no information about customer age available in the current data.
```
