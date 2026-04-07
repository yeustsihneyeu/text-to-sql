# Answer Generation Evaluation Report

Dataset size: 20 questions

## Summary

| model | faithfulness_rate | avg_faithfulness_score | avg_generation_latency_seconds |
| --- | ---: | ---: | ---: |
| qwen2.5:7b | 0.950 | 0.875 | 2.928 |
| gemma2:9b | 0.900 | 0.867 | 3.612 |
| qwen3:8b | 0.900 | 0.867 | 26.774 |
| llama3.2:latest | 0.750 | 0.717 | 1.560 |
| gpt-4.1 | 0.900 | 0.800 | 1.359 |

## Model: qwen2.5:7b

- faithfulness_rate: 0.950
- avg_faithfulness_score: 0.875
- avg_generation_latency_seconds: 2.928

### easy_01 - How many customers do we have in total?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.564

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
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

#### predicted_answer
```text
We have a total of 99,441 customers.
```

### easy_02 - How many customers are there in each state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 4.280

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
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

#### predicted_answer
```text
There are customers distributed across 27 states, with the highest number of customers in SP (41,746) followed by RJ (12,852), MG (11,635), RS (5,466), and PR (5,045).
```

### easy_03 - Can you break down orders by status?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 3.545

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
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

#### predicted_answer
```text
The orders have been broken down by status, showing that the majority of orders (96,478) are delivered. Other statuses include shipped (1,107), canceled (625), unavailable (609), invoiced (314), processing (301), created (5), and approved (2).
```

### easy_04 - How many delivered orders were placed in 2018?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.718

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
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

#### predicted_answer
```text
In 2018, there were 52,783 delivered orders.
```

### easy_05 - What's the average payment amount for each payment type?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 2.268

#### gold_sql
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

#### predicted_answer
```text
The average payment amount for each payment type ranges from $65.70 for vouchers to $163.32 for credit cards.
```

### easy_06 - Show me the 5 most expensive order items.

- faithful: False
- faithfulness_score: 0.000
- generation_latency_seconds: 3.235
- faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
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

#### predicted_answer
```text
The 5 most expensive order items have prices ranging from $4,690.00 to $6,729.00.
```

### easy_07 - What's the average review score overall?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.429

#### gold_sql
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

#### predicted_answer
```text
The average review score overall is 4.086.
```

### easy_08 - How many 1-star reviews do we have?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.429

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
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

#### predicted_answer
```text
We have 11,424 one-star reviews.
```

### easy_09 - How many sellers are there in each state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 3.526

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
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

#### predicted_answer
```text
There are sellers in 23 different states. The state with the most sellers is SP (1849), followed by PR (349), MG (244), SC (190), and RJ (171).
```

### easy_10 - How many products are missing a category?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.366

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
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

#### predicted_answer
```text
There are 610 products missing a category.
```

### easy_11 - How many qualified leads did we get each month in 2018?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 3.295

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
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

#### predicted_answer
```text
In 2018, we received 1,141 qualified leads in January, 1,028 in February, 1,174 in March, 1,352 in April, and 1,303 in May.
```

### easy_12 - How many closed leads are in each business segment?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 12.319

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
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

#### predicted_answer
```text
The number of closed leads for each business segment is as follows:

- Home Decor: 105 leads
- Health & Beauty: 93 leads
- Car Accessories: 77 leads
- Household Utilities: 71 leads
- Construction Tools & House & Garden: 69 leads
- Audio Video & Electronics: 64 leads
- Computers: 34 leads
- Pet: 30 leads
- Food & Supplements: 28 leads
- Food & Drink: 26 leads
- Sports & Leisure: 25 leads
- Bed, Bath & Table: 22 leads
- Bags & Backpacks: 22 leads
- Toys: 20 leads
- Fashion Accessories: 19 leads
- Home Office Furniture: 14 leads
- Stationery: 13 leads
- Phone & Mobile: 13 leads
- Small Appliances: 12 leads
- Handcrafted: 12 leads
- Baby: 10 leads
- Music Instruments: 9 leads
- Books: 9 leads
- Watches: 8 leads
- Jewelry: 8 leads
- Home Appliances: 7 leads
- Party: 5 leads
- Gifts: 5 leads
- Other: 3 leads
- Air Conditioning: 3 leads
- Perfume: 2 leads
- Games & Consoles: 2 leads
- Religious: 1 lead
- Unknown Segment: 1 lead
```

### easy_13 - How many orders came from customers in Sao Paulo?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.466

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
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

#### predicted_answer
```text
15,540 orders came from customers in São Paulo.
```

### easy_14 - What's the total payment amount for canceled orders?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.738

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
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

#### predicted_answer
```text
The total payment amount for canceled orders is $143,255.60.
```

### easy_15 - What are the top 10 seller cities by seller count?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 5.422

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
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

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 4.121

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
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

#### predicted_answer
```text
The average freight cost by seller state varies, with RO having the highest at approximately 50.91, followed by CE at about 46.38, and PB at around 39.20.
```

### easy_17 - Which English product categories have the most products?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 2.368

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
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

#### predicted_answer
```text
The English product category with the most products is "bed_bath_table" with 3029 products.
```

### easy_18 - How many orders used voucher payments?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.333

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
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

#### predicted_answer
```text
3,866 orders used voucher payments.
```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.869

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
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

#### predicted_answer
```text
The average declared monthly revenue for closed leads with a company is $173,500.
```

### easy_20 - What's each customer's age?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.274

#### gold_sql
```sql
cannot_answer
```

#### gold_result
```json
null
```

#### predicted_answer
```text
No data is available to determine each customer's age.
```

## Model: gemma2:9b

- faithfulness_rate: 0.900
- avg_faithfulness_score: 0.867
- avg_generation_latency_seconds: 3.612

### easy_01 - How many customers do we have in total?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 9.095

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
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

#### predicted_answer
```text
We have a total of 99,441 customers.  

```

### easy_02 - How many customers are there in each state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 4.769

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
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

#### predicted_answer
```text
There are 41,746 customers in SP, 12,852 in RJ, 11,635 in MG, and so on, down to 46 in RR.  

```

### easy_03 - Can you break down orders by status?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 4.281

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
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

#### predicted_answer
```text
There are 96,478 delivered orders, followed by 1,107 shipped orders.  The remaining order statuses have significantly fewer occurrences: canceled (625), unavailable (609), invoiced (314), processing (301), created (5), and approved (2). 



```

### easy_04 - How many delivered orders were placed in 2018?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 2.185

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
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

#### predicted_answer
```text
There were 52,783 delivered orders placed in 2018.  

```

### easy_05 - What's the average payment amount for each payment type?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 4.064

#### gold_sql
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

#### predicted_answer
```text
The average payment amount is highest for credit cards at $163.32, followed by boleto at $145.03, debit card at $142.57, voucher at $65.70, and not defined at $0.00. 



```

### easy_06 - Show me the 5 most expensive order items.

- faithful: False
- faithfulness_score: 0.333
- generation_latency_seconds: 5.463
- faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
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

#### predicted_answer
```text
The 5 most expensive order items are:

1.  6735.00 
2.  6729.00 
3.  6499.00 
4.  4799.00 
5.  4690.00  



```

### easy_07 - What's the average review score overall?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.817

#### gold_sql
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

#### predicted_answer
```text
The average review score overall is 4.09.  

```

### easy_08 - How many 1-star reviews do we have?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.854

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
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

#### predicted_answer
```text
We have 11424 one-star reviews.  

```

### easy_09 - How many sellers are there in each state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 5.264

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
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

#### predicted_answer
```text
There are 1849 sellers in SP, 349 in PR, 244 in MG, and so on, with only 1 seller each in AM, AC, PA, MA, PI, RO, SE, MT, MS, RN, PB, CE, PE, BA, ES, DF, GO, and RS.  

```

### easy_10 - How many products are missing a category?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.782

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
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

#### predicted_answer
```text
There are 610 products missing a category.  

```

### easy_11 - How many qualified leads did we get each month in 2018?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 3.161

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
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

#### predicted_answer
```text
In 2018, we got between 1,028 and 1,352 qualified leads each month.  

```

### easy_12 - How many closed leads are in each business segment?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 4.998

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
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

#### predicted_answer
```text
There are closed leads in each business segment ranging from 105 (home decor) to 1 closed lead (religious).  

```

### easy_13 - How many orders came from customers in Sao Paulo?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.966

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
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

#### predicted_answer
```text
There are 15,540 orders from customers in Sao Paulo.  

```

### easy_14 - What's the total payment amount for canceled orders?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 2.229

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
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

#### predicted_answer
```text
The total payment amount for canceled orders is $143,255.60.  

```

### easy_15 - What are the top 10 seller cities by seller count?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 5.217

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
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

#### predicted_answer
```text
The top 10 cities by seller count are: São Paulo (694 sellers), Curitiba (127 sellers), Rio de Janeiro (96 sellers), Belo Horizonte (68 sellers), Ribeirão Preto (52 sellers), Guarulhos (50 sellers), Ibitinga (49 sellers), Santo André (45 sellers), Campinas (41 sellers), and Maringá (40 sellers). 

```

### easy_16 - What's the average freight cost by seller state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 4.635

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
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

#### predicted_answer
```text
The average freight cost by seller state ranges from $50.91 in RO to $18.45 in SP. 

```

### easy_17 - Which English product categories have the most products?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 3.734

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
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

#### predicted_answer
```text
The English product categories with the most products are: bed_bath_table (3029), sports_leisure (2867), and furniture_decor (2657). 

```

### easy_18 - How many orders used voucher payments?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.708

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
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

#### predicted_answer
```text
3866 orders used voucher payments.  

```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 2.176

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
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

#### predicted_answer
```text
The average declared monthly revenue for closed leads with a company is $173,500. 

```

### easy_20 - What's each customer's age?

- faithful: False
- faithfulness_score: 0.000
- generation_latency_seconds: 1.849
- faithfulness_error: Answer should indicate that the question cannot be answered from the data.

#### gold_sql
```sql
cannot_answer
```

#### gold_result
```json
null
```

#### predicted_answer
```text
I can't tell you each customer's age because that information isn't available.  

```

## Model: qwen3:8b

- faithfulness_rate: 0.900
- avg_faithfulness_score: 0.867
- avg_generation_latency_seconds: 26.774

### easy_01 - How many customers do we have in total?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 8.686

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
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

#### predicted_answer
```text
We have 99,441 customers in total.
```

### easy_02 - How many customers are there in each state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 23.988

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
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

#### predicted_answer
```text
The states with the most customers are SP (41,746), RJ (12,852), and MG (11,635). Other states have fewer customers.
```

### easy_03 - Can you break down orders by status?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 17.917

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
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

#### predicted_answer
```text
Orders are distributed across statuses as follows, ranked by volume:  
- **Delivered**: 96,478 orders  
- **Shipped**: 1,107 orders  
- **Canceled**: 625 orders  
- **Unavailable**: 609 orders  
- **Invoiced**: 314 orders  
- **Processing**: 301 orders  
- **Created**: 5 orders  
- **Approved**: 2 orders
```

### easy_04 - How many delivered orders were placed in 2018?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 8.399

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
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

#### predicted_answer
```text
In 2018, there were 52,783 delivered orders.
```

### easy_05 - What's the average payment amount for each payment type?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 15.484

#### gold_sql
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

#### predicted_answer
```text
The average payment amounts by type are:  
- **Credit card**: $163.32  
- **Boleto**: $145.03  
- **Debit card**: $142.57  
- **Voucher**: $65.70  
- **Not defined**: $0.00  

Credit card payments have the highest average, while "not defined" payments have an average of $0.00.
```

### easy_06 - Show me the 5 most expensive order items.

- faithful: False
- faithfulness_score: 0.333
- generation_latency_seconds: 33.362
- faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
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

#### predicted_answer
```text
The 5 most expensive order items are:  
1. $6735.00  
2. $6729.00  
3. $6499.00  
4. $4799.00  
5. $4690.00
```

### easy_07 - What's the average review score overall?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 18.822

#### gold_sql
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

#### predicted_answer
```text
The average review score overall is 4.0864.
```

### easy_08 - How many 1-star reviews do we have?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 6.733

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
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

#### predicted_answer
```text
There are 11,424 one-star reviews.
```

### easy_09 - How many sellers are there in each state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 84.460

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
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

#### predicted_answer
```text
The states with the most sellers are SP (1,849), PR (349), and MG (244). Other states have fewer sellers, with the lowest being PI, PA, MA, AM, and AC, each with 1 seller.
```

### easy_10 - How many products are missing a category?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 5.015

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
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

#### predicted_answer
```text
There are 610 products without a specified category.
```

### easy_11 - How many qualified leads did we get each month in 2018?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 42.941

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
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

#### predicted_answer
```text
In 2018, the number of qualified leads each month were: January 1,141, February 1,028, March 1,174, April 1,352, and May 1,303.
```

### easy_12 - How many closed leads are in each business segment?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 74.493

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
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

#### predicted_answer
```text
The number of closed leads in each business segment, ordered from highest to lowest, are:  
Home Decor (105), Health Beauty (93), Car Accessories (77), Household Utilities (71), Construction Tools & House Garden (69), Audio-Video Electronics (64), Computers (34), Pet (30), Food Supplement (28), Food Drink (26), Sports Leisure (25), Bed Bath Table (22), Bags Backpacks (22), Toys (20), Fashion Accessories (19), Home Office Furniture (14), Stationery (13), Phone Mobile (13), Small Appliances (12), Handcrafted (12), Baby (10), Music Instruments (9), Books (9), Watches (8), Jewerly (8), Home Appliances (7), Party (5), Gifts (5), Other (3), Air Conditioning (3), Perfume (2), Games Consoles (2), Religious (1), and null (1).
```

### easy_13 - How many orders came from customers in Sao Paulo?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 8.163

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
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

#### predicted_answer
```text
There were 15,540 orders placed by customers in Sao Paulo.
```

### easy_14 - What's the total payment amount for canceled orders?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 6.386

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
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

#### predicted_answer
```text
The total payment amount for canceled orders is $143,255.60.
```

### easy_15 - What are the top 10 seller cities by seller count?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 26.453

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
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

#### predicted_answer
```text
The top 10 seller cities by seller count are:  
1. São Paulo (694 sellers)  
2. Curitiba (127 sellers)  
3. Rio de Janeiro (96 sellers)  
4. Belo Horizonte (68 sellers)  
5. Ribeirão Preto (52 sellers)  
6. Guarulhos (50 sellers)  
7. Ibitinga (49 sellers)  
8. Santo André (45 sellers)  
9. Campinas (41 sellers)  
10. Maringá (40 sellers)
```

### easy_16 - What's the average freight cost by seller state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 13.396

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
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

#### predicted_answer
```text
The average freight cost varies by seller state, with the highest average of **$50.91** in RO, followed by **$46.38** in CE, and **$39.19** in PB. The list is ordered from highest to lowest average freight cost.
```

### easy_17 - Which English product categories have the most products?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 57.778

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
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

#### predicted_answer
```text
The English product categories with the most products are **bed_bath_table** (3,029), **sports_leisure** (2,867), and **furniture_decor** (2,657).
```

### easy_18 - How many orders used voucher payments?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 6.048

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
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

#### predicted_answer
```text
3,866 orders used voucher payments.
```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 67.526

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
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

#### predicted_answer
```text
The average declared monthly revenue for closed leads with a company is $173,500.
```

### easy_20 - What's each customer's age?

- faithful: False
- faithfulness_score: 0.000
- generation_latency_seconds: 9.420
- faithfulness_error: Answer should indicate that the question cannot be answered from the data.

#### gold_sql
```sql
cannot_answer
```

#### gold_result
```json
null
```

#### predicted_answer
```text
The information about customers' ages cannot be retrieved from the database.
```

## Model: llama3.2:latest

- faithfulness_rate: 0.750
- avg_faithfulness_score: 0.717
- avg_generation_latency_seconds: 1.560

### easy_01 - How many customers do we have in total?

- faithful: False
- faithfulness_score: 0.000
- generation_latency_seconds: 5.231
- faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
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

#### predicted_answer
```text
There are 94,441 customers in total.
```

### easy_02 - How many customers are there in each state?

- faithful: False
- faithfulness_score: 0.000
- generation_latency_seconds: 1.216
- faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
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

#### predicted_answer
```text
There are 27 customers in each of the states in descending order.
```

### easy_03 - Can you break down orders by status?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.441

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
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

#### predicted_answer
```text
The orders can be broken down into eight categories based on their status. The most recent order was delivered with 96,478 units shipped. The least recent orders are currently approved or in the process of being created, with just a few units each.
```

### easy_04 - How many delivered orders were placed in 2018?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.777

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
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

#### predicted_answer
```text
There were 52,783 delivered orders placed in 2018.
```

### easy_05 - What's the average payment amount for each payment type?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 1.541

#### gold_sql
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

#### predicted_answer
```text
The average payment amount for each payment type varies as follows: credit card payments have an average of $163.32, debit card payments have an average of $142.57, and vouchers have an average of $65.70. No data was found for 'boleto' payments.
```

### easy_06 - Show me the 5 most expensive order items.

- faithful: False
- faithfulness_score: 0.333
- generation_latency_seconds: 1.925
- faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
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

#### predicted_answer
```text
The 5 most expensive order items are: 

* Product #1: $6735.00
* Product #2: $6729.00
* Product #3: $6499.00
* Product #4: $4799.00
* Product #5: $4690.00
```

### easy_07 - What's the average review score overall?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.698

#### gold_sql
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

#### predicted_answer
```text
The average review score overall is 4.09 out of 5.
```

### easy_08 - How many 1-star reviews do we have?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.679

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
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

#### predicted_answer
```text
There are 11,424 1-star reviews.
```

### easy_09 - How many sellers are there in each state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.032

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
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

#### predicted_answer
```text
There are 1849 sellers in SP.
```

### easy_10 - How many products are missing a category?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.602

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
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

#### predicted_answer
```text
There are 610 products missing a category.
```

### easy_11 - How many qualified leads did we get each month in 2018?

- faithful: False
- faithfulness_score: 0.000
- generation_latency_seconds: 1.008
- faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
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

#### predicted_answer
```text
In 2018, we received a total of 5,306 qualified leads across all months.
```

### easy_12 - How many closed leads are in each business segment?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 4.904

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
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

#### predicted_answer
```text
There are 34 closed leads across all business segments. The breakdown is as follows: home_decor with 105 closed leads, health_beauty with 93, car_accessories with 77, household_utilities with 71, construction_tools_house_garden with 69, audio_video_electronics with 64, computers with 34, pet with 30, food_supplement with 28, food_drink with 26, sports_leisure with 25, bed_bath_table with 22, bags_backpacks with 22, toys with 20, fashion_accessories with 19, home_office_furniture with 14, stationery with 13, phone_mobile with 13, small_appliances with 12, handcrafted with 12, baby with 10, music_instruments with 9, books with 9, watches with 8, jewerly with 8, home_appliances with 7, party with 5, gifts with 5, other with 3, air_conditioning with 3, perfume with 2, games_consoles with 2, religious with 1, and one with no business segment information.
```

### easy_13 - How many orders came from customers in Sao Paulo?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.729

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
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

#### predicted_answer
```text
There were 15,540 orders placed by customers from Sao Paulo.
```

### easy_14 - What's the total payment amount for canceled orders?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.744

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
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

#### predicted_answer
```text
The total payment amount for canceled orders is $143,255.60.
```

### easy_15 - What are the top 10 seller cities by seller count?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 2.001

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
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

#### predicted_answer
```text
The top 10 seller cities with the most sellers are Sao Paulo with 694 sellers, Curitiba with 127 sellers, Rio de Janeiro with 96 sellers, Belo Horizonte with 68 sellers, Ribeirao Preto with 52 sellers, Guarulhos with 50 sellers, Ibatinga with 49 sellers, and the remaining cities have fewer than 50 sellers.
```

### easy_16 - What's the average freight cost by seller state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.834

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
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

#### predicted_answer
```text
The average freight cost by state is as follows: The state with the highest average freight cost is RO at $50.91, while the states with the lowest average freight costs are PR ($22.72) and DF ($20.57).
```

### easy_17 - Which English product categories have the most products?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 2.805

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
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

#### predicted_answer
```text
The top 10 English product categories with the most products are:

1. Bed, bath, and tableware: 3,029 products
2. Sports and leisure goods: 2,867 products
3. Furniture and decor items: 2,657 products
4. Health and beauty products: 2,444 products
5. Housewares: 2,335 products
6. Automobile parts: 1,900 products
7. Computer accessories: 1,639 products
8. Toys: 1,411 products
9. Watches and gifts: 1,329 products
10. Telecommunications equipment: 1,134 products
```

### easy_18 - How many orders used voucher payments?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.681

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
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

#### predicted_answer
```text
There were 3866 orders that used voucher payments.
```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.774

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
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

#### predicted_answer
```text
The average declared monthly revenue for closed leads with a company is $173,500.
```

### easy_20 - What's each customer's age?

- faithful: False
- faithfulness_score: 0.000
- generation_latency_seconds: 0.573
- faithfulness_error: Answer should indicate that the question cannot be answered from the data.

#### gold_sql
```sql
cannot_answer
```

#### gold_result
```json
null
```

#### predicted_answer
```text
No information is available about each customer's age.
```

## Model: gpt-4.1

- faithfulness_rate: 0.900
- avg_faithfulness_score: 0.800
- avg_generation_latency_seconds: 1.359

### easy_01 - How many customers do we have in total?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.620

#### gold_sql
```sql
SELECT COUNT(*) AS customer_count FROM customers;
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

#### predicted_answer
```text
There are a total of 99,441 customers.
```

### easy_02 - How many customers are there in each state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.890

#### gold_sql
```sql
SELECT customer_state, COUNT(*) AS customer_count FROM customers GROUP BY customer_state ORDER BY customer_count DESC;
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

#### predicted_answer
```text
There are customers in 27 different states. The largest numbers are in São Paulo (SP) with 41,746 customers, followed by Rio de Janeiro (RJ) with 12,852, and Minas Gerais (MG) with 11,635. The states with the fewest customers are Roraima (RR) with 46, Amapá (AP) with 68, and Acre (AC) with 81.
```

### easy_03 - Can you break down orders by status?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.351

#### gold_sql
```sql
SELECT order_status, COUNT(*) AS order_count FROM orders GROUP BY order_status ORDER BY order_count DESC;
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

#### predicted_answer
```text
Most orders are "delivered" (96,478), followed by "shipped" (1,107) and "canceled" (625). Other statuses like "unavailable," "invoiced," and "processing" have fewer orders, while "created" and "approved" are rare.
```

### easy_04 - How many delivered orders were placed in 2018?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.964

#### gold_sql
```sql
SELECT COUNT(*) AS delivered_orders_2018 FROM orders WHERE order_status = 'delivered' AND date(order_purchase_timestamp) >= '2018-01-01' AND date(order_purchase_timestamp) < '2019-01-01';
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

#### predicted_answer
```text
There were 52,783 delivered orders placed in 2018.
```

### easy_05 - What's the average payment amount for each payment type?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.884

#### gold_sql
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

#### predicted_answer
```text
The average payment amount is highest for credit cards at about 163.32, followed by boleto and debit cards at around 145.03 and 142.57 respectively. Voucher payments average 65.70, while undefined payment types have an average amount of 0.
```

### easy_06 - Show me the 5 most expensive order items.

- faithful: False
- faithfulness_score: 0.000
- generation_latency_seconds: 0.917
- faithfulness_error: Answer does not mention enough values supported by the gold result.

#### gold_sql
```sql
SELECT order_id, order_item_id, product_id, price FROM order_items ORDER BY price DESC LIMIT 5;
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

#### predicted_answer
```text
The 5 most expensive order items range in price from $4,690 to $6,735.
```

### easy_07 - What's the average review score overall?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.127

#### gold_sql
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

#### predicted_answer
```text
The average review score overall is approximately 4.09.
```

### easy_08 - How many 1-star reviews do we have?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.056

#### gold_sql
```sql
SELECT COUNT(*) AS one_star_review_count FROM order_reviews WHERE review_score = 1;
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

#### predicted_answer
```text
There are 11,424 one-star reviews.
```

### easy_09 - How many sellers are there in each state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 3.344

#### gold_sql
```sql
SELECT seller_state, COUNT(*) AS seller_count FROM sellers GROUP BY seller_state ORDER BY seller_count DESC;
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

#### predicted_answer
```text
The state with the most sellers is SP with 1,849 sellers, followed by PR with 349 sellers and MG with 244. Other states have fewer sellers, with many having fewer than 50 each.
```

### easy_10 - How many products are missing a category?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.921

#### gold_sql
```sql
SELECT COUNT(*) AS uncategorized_product_count FROM products WHERE product_category_name IS NULL;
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

#### predicted_answer
```text
There are 610 products that are missing a category.
```

### easy_11 - How many qualified leads did we get each month in 2018?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 1.230

#### gold_sql
```sql
SELECT strftime('%Y-%m', first_contact_date) AS contact_month, COUNT(*) AS lead_count FROM leads_qualified WHERE date(first_contact_date) >= '2018-01-01' AND date(first_contact_date) < '2019-01-01' GROUP BY strftime('%Y-%m', first_contact_date) ORDER BY contact_month;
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

#### predicted_answer
```text
In 2018, the number of qualified leads per month ranged from about 1,028 to 1,352, with the highest in April (1,352) and the lowest in February (1,028).
```

### easy_12 - How many closed leads are in each business segment?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 1.264

#### gold_sql
```sql
SELECT business_segment, COUNT(*) AS closed_lead_count FROM leads_closed GROUP BY business_segment ORDER BY closed_lead_count DESC;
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

#### predicted_answer
```text
There are closed leads in 34 different business segments. The segments with the most closed leads are home decor (105 leads), health and beauty (93), and car accessories (77). Other segments have fewer closed leads, with the lowest counts in categories like religious and unspecified, each with only 1 closed lead.
```

### easy_13 - How many orders came from customers in Sao Paulo?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.089

#### gold_sql
```sql
SELECT COUNT(*) AS order_count FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE lower(c.customer_city) = 'sao paulo';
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

#### predicted_answer
```text
There were 15,540 orders from customers in Sao Paulo.
```

### easy_14 - What's the total payment amount for canceled orders?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.496

#### gold_sql
```sql
SELECT SUM(op.payment_value) AS total_canceled_payment_value FROM orders o JOIN order_payments op ON o.order_id = op.order_id WHERE o.order_status = 'canceled';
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

#### predicted_answer
```text
The total payment amount for canceled orders is 143,255.60.
```

### easy_15 - What are the top 10 seller cities by seller count?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 1.164

#### gold_sql
```sql
SELECT seller_city, COUNT(*) AS seller_count FROM sellers GROUP BY seller_city ORDER BY seller_count DESC LIMIT 10;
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

#### predicted_answer
```text
The city with the highest number of sellers is São Paulo, followed by Curitiba and Rio de Janeiro. These are the top cities with the most sellers.
```

### easy_16 - What's the average freight cost by seller state?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.789

#### gold_sql
```sql
SELECT s.seller_state, AVG(oi.freight_value) AS avg_freight_value FROM order_items oi JOIN sellers s ON oi.seller_id = s.seller_id GROUP BY s.seller_state ORDER BY avg_freight_value DESC;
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

#### predicted_answer
```text
The average freight cost varies significantly by seller state. The highest average freight costs are in RO (Rondônia) at about 50.91 and CE (Ceará) at 46.38, while the lowest is in SP (São Paulo) at 18.45. States in the North and Northeast generally have higher average freight costs, while major states in the Southeast and South tend to have lower costs.
```

### easy_17 - Which English product categories have the most products?

- faithful: True
- faithfulness_score: 0.500
- generation_latency_seconds: 1.282

#### gold_sql
```sql
SELECT pct.product_category_name_english, COUNT(*) AS product_count FROM products p JOIN product_category_name_translation pct ON p.product_category_name = pct.product_category_name GROUP BY pct.product_category_name_english ORDER BY product_count DESC LIMIT 10;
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

#### predicted_answer
```text
The English product categories with the most products are "bed_bath_table," followed by "sports_leisure," and "furniture_decor." These categories have the highest number of products available.
```

### easy_18 - How many orders used voucher payments?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 1.228

#### gold_sql
```sql
SELECT COUNT(DISTINCT order_id) AS voucher_order_count FROM order_payments WHERE payment_type = 'voucher';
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

#### predicted_answer
```text
A total of 3,866 orders used voucher payments.
```

### easy_19 - What's the average declared monthly revenue for closed leads that have a company?

- faithful: True
- faithfulness_score: 1.000
- generation_latency_seconds: 0.921

#### gold_sql
```sql
SELECT AVG(declared_monthly_revenue) AS avg_declared_monthly_revenue FROM leads_closed WHERE has_company = 1;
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

#### predicted_answer
```text
The average declared monthly revenue for closed leads with a company is 173,500.
```

### easy_20 - What's each customer's age?

- faithful: False
- faithfulness_score: 0.000
- generation_latency_seconds: 0.652
- faithfulness_error: Answer should indicate that the question cannot be answered from the data.

#### gold_sql
```sql
cannot_answer
```

#### gold_result
```json
null
```

#### predicted_answer
```text
Sorry, I don’t have information about each customer's age.
```
