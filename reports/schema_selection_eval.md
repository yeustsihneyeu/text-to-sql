# Schema Selection Evaluation Report

Dataset size: 20 questions

## Summary

| model | avg_precision | avg_recall | avg_f1 | exact_match_accuracy | json_validity_rate | avg_generation_latency_seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| qwen2.5:7b | 0.950 | 0.950 | 0.950 | 0.950 | 1.000 | 6.675 |
| gemma2:9b | 0.850 | 0.950 | 0.883 | 0.750 | 1.000 | 8.504 |
| qwen3:8b | 0.950 | 0.950 | 0.950 | 0.950 | 1.000 | 5.634 |
| qwen3.5:4b | 0.000 | 0.000 | 0.000 | 0.050 | 0.000 | 11.760 |
| llama3.2:latest | 0.692 | 0.950 | 0.775 | 0.450 | 1.000 | 3.892 |
| gpt-4.1 | 0.950 | 0.950 | 0.950 | 0.950 | 1.000 | 2.694 |

## Model: qwen2.5:7b

- avg_precision: 0.950
- avg_recall: 0.950
- avg_f1: 0.950
- exact_match_accuracy: 0.950
- json_validity_rate: 1.000
- avg_generation_latency_seconds: 6.675

### How many customers do we have in total?

- expected_tables: ['customers']
- predicted_tables: ['customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 11.469

#### raw_response
```json
{
  "selected_tables": ["customers"],
  "reasoning": "The user's question is about counting the total number of customers. The 'customers' table directly contains this information through the unique identifier `customer_unique_id`. There is no need to include the 'orders' or 'order_reviews' tables as they do not provide additional necessary data for answering the question.",
  "join_hints": []
}
```

### How many customers are there in each state?

- expected_tables: ['customers']
- predicted_tables: ['customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.151

#### raw_response
```json
{
  "selected_tables": ["customers"],
  "reasoning": "The user question asks for the number of customers in each state. The 'customers' table contains the necessary information: customer_state, which indicates the state of each customer. Other tables such as 'geolocation', 'orders', 'sellers', and 'order_reviews' do not contain direct information about the count of customers per state.",
  "join_hints": []
}
```

### Can you break down orders by status?

- expected_tables: ['orders']
- predicted_tables: ['orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.757

#### raw_response
```json
{
  "selected_tables": ["orders"],
  "reasoning": "The user's question is to break down orders by status. The 'orders' table contains the 'order_status' column, which is directly relevant to this task. None of the other tables (order_items, order_reviews, and order_payments) contain information about the order status necessary to answer the question.",
  "join_hints": [
    "No joins are required since the 'orders' table alone contains all the necessary information."
  ]
}
```

### How many delivered orders were placed in 2018?

- expected_tables: ['orders']
- predicted_tables: ['orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.886

#### raw_response
```json
{ "selected_tables": [ "orders" ], "reasoning": "The user question asks for the number of orders delivered in 2018. The 'orders' table contains the column 'order_delivered_customer_date', which indicates when an order was delivered, and also includes the year of delivery. No other tables are necessary since they do not contain relevant information about deliveries or the year of delivery." , "join_hints": [] }
```

### What's the average payment amount for each payment type?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.229

#### raw_response
```json
{
  "selected_tables": ["order_payments"],
  "reasoning": "The user question asks for the average payment amount for each payment type. The 'order_payments' table contains columns that directly relate to this requirement: 'payment_type' and 'payment_value'. No data from the 'leads_closed' table is necessary since it does not contain any information related to payments or their types.",
  "join_hints": []
}
```

### Show me the 5 most expensive order items.

- expected_tables: ['order_items']
- predicted_tables: ['order_items']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.137

#### raw_response
```json
{ "selected_tables": [ "order_items" ], "reasoning": "The user's question asks for the 5 most expensive order items. The 'order_items' table contains the 'price' column, which is necessary to determine the most expensive items. No other tables are required as they do not contain relevant information about the order items." , "join_hints": [] }
```

### What's the average review score overall?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.994

#### raw_response
```json
{
  "selected_tables": ["order_reviews"],
  "reasoning": "The user's question is about the average review score overall. The 'order_reviews' table contains the necessary column 'review_score', which directly addresses the required information. The 'leads_closed' table does not contain any relevant columns for calculating an average review score, so it can be excluded.",
  "join_hints": []
}
```

### How many 1-star reviews do we have?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.414

#### raw_response
```json
{ "selected_tables": [ "order_reviews" ], "reasoning": "To answer the question 'How many 1-star reviews do we have?', only the 'order_reviews' table is necessary. This table contains the column 'review_score', which indicates the star rating of each review, and thus can be used to filter for 1-star reviews.", "join_hints": [] }
```

### How many sellers are there in each state?

- expected_tables: ['sellers']
- predicted_tables: ['sellers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.399

#### raw_response
```json
{
  "selected_tables": ["sellers"],
  "reasoning": "The user's question is asking about the number of sellers in each state. The 'sellers' table contains columns for seller_state, which directly relates to the required information. No other tables are needed as they do not provide relevant data to answer the specific question.",
  "join_hints": []
}
```

### How many products are missing a category?

- expected_tables: ['products']
- predicted_tables: ['products']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.151

#### raw_response
```json
{
  "selected_tables": [
    "products"
  ],
  "reasoning": "To answer the question 'How many products are missing a category?', we need to identify products that do not have an associated category. The 'products' table contains the column `product_category_name`, which is likely to be NULL for products without a category. No joins are necessary since this information can be directly queried from the 'products' table.",
  "join_hints": []
}
```

### How many qualified leads did we get each month in 2018?

- expected_tables: ['leads_qualified']
- predicted_tables: ['leads_qualified']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.025

#### raw_response
```json
{ "selected_tables": [ "leads_qualified" ], "reasoning": "The user question asks for the number of qualified leads each month in 2018. The 'leads_qualified' table contains information about marketing qualified leads, including their first contact date ('first_contact_date') which can be used to filter by year and count the leads per month. There is no need to join with other tables as the required data is available directly from this table.", "join_hints": [] }
```

### How many closed leads are in each business segment?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.213

#### raw_response
```json
{ "selected_tables": [ "leads_closed" ], "reasoning": "The user's question asks for the number of closed leads in each business segment. The 'leads_closed' table contains the necessary columns: 'business_segment' to identify segments and implicitly 'mql_id' or a similar identifier to count unique leads. There is no need to include the 'leads_qualified' table as it does not contain information about closed deals or business segments relevant to answering the specific question." , "join_hints": [] }
```

### How many orders came from customers in Sao Paulo?

- expected_tables: ['orders', 'customers']
- predicted_tables: ['orders', 'customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.015

#### raw_response
```json
{
  "selected_tables": ["orders", "customers"],
  "reasoning": "To answer the user's question, we need to count orders that originated from customers in Sao Paulo. The 'orders' table contains order-related information including the customer ID, while the 'customers' table has details about the customers, including their city and state.",
  "join_hints": [
    "orders.customer_id = customers.customer_id"
  ]
}
```

### What's the total payment amount for canceled orders?

- expected_tables: ['orders', 'order_payments']
- predicted_tables: ['order_payments', 'orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 9.702

#### raw_response
```json
{ "selected_tables": [ "order_payments", "orders" ], "reasoning": "To answer the user's question about the total payment amount for canceled orders, we need both the `order_payments` and `orders` tables. The `order_payments` table provides the payment values, while the `orders` table contains the order statuses that allow us to filter for canceled orders. There is no direct foreign key between these tables, but given their shared context in managing order payments, it's logical to infer a join on `order_id`. However, since we are not providing SQL and only focusing on selecting relevant tables, no explicit join conditions are needed." , "join_hints": [ "Consider joining `order_payments` with `orders` ON `order_id` to filter for canceled orders before calculating the total payment amount." ] }
```

### What are the top 10 seller cities by seller count?

- expected_tables: ['sellers']
- predicted_tables: ['sellers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.790

#### raw_response
```json
{
  "selected_tables": ["sellers"],
  "reasoning": "The user question asks for the top 10 seller cities by seller count. The 'sellers' table contains all necessary information to answer this question, including the columns 'seller_id', 'seller_city'. No joins are required as the other tables do not contain relevant information for answering the specific question.",
  "join_hints": []
}
```

### What's the average freight cost by seller state?

- expected_tables: ['order_items', 'sellers']
- predicted_tables: ['sellers', 'order_items']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 8.684

#### raw_response
```json
{
  "selected_tables": [
    "sellers",
    "order_items"
  ],
  "reasoning": "The user question asks for the average freight cost by seller state. The `sellers` table contains information about the sellers, including their state (`seller_state`). The `order_items` table includes columns for both the seller ID (`seller_id`) and the freight value (`freight_value`), which are necessary to calculate the average freight cost per seller state.",
  "join_hints": [
    "To join these tables, we would use the `seller_id` column from the `order_items` table with the corresponding `seller_id` in the `sellers` table."
  ]
}
```

### Which English product categories have the most products?

- expected_tables: ['products', 'product_category_name_translation']
- predicted_tables: ['products', 'product_category_name_translation']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.698

#### raw_response
```json
{ "selected_tables": [ "products", "product_category_name_translation" ], "reasoning": "To answer the question 'Which English product categories have the most products?', we need to count the number of products in each category and filter by language. The 'products' table contains the necessary product_category_name, which can be translated using the 'product_category_name_translation' table." , "join_hints": [ "INNER JOIN product_category_name_translation ON products.product_category_name = product_category_name_translation.product_category_name" ] }
```

### How many orders used voucher payments?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.120

#### raw_response
```json
{ "selected_tables": [ "order_payments" ], "reasoning": "The user question asks about voucher payments, which is directly related to the 'payment_type' column in the 'order_payments' table. There are no other tables that mention or imply information about payment types, so we do not need to join any additional tables." , "join_hints": [] }
```

### What's the average declared monthly revenue for closed leads that have a company?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 7.739

#### raw_response
```json
{
  "selected_tables": ["leads_closed"],
  "reasoning": "The user's question asks for the average declared monthly revenue of closed leads that have a company. The 'leads_closed' table contains the necessary columns such as 'declared_monthly_revenue', 'has_company', and indicates that these are closed leads through the context of the column names and table description. The 'leads_qualified' table, while containing lead information, does not include the required revenue data and is therefore excluded.",
  "join_hints": [
    "Since there are no foreign keys in either table, we infer a direct relationship with the condition `has_company = true`."
  ]
}
```

### What's each customer's age?

- expected_tables: []
- predicted_tables: ['customers', 'orders']
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: True
- generation_latency_seconds: 9.924

#### raw_response
```json
{ "selected_tables": ["customers", "orders"], "reasoning": "To answer the user's question 'What's each customer's age?', we need to identify customers and determine their ages. The `customers` table provides basic customer information such as `customer_id`, which can be used to link with orders. The `orders` table contains the `order_purchase_timestamp`, which, when combined with the `customers` table, allows us to calculate the customer's age based on their date of birth or by inferring it from the time since purchase if a birthdate is not available. We exclude the `order_reviews` table as it does not contain any age-related information." , "join_hints": [ "The `customer_id` in the `orders` table can be joined with the `customer_id` in the `customers` table to get customer details and order timestamps." ] }
```

## Model: gemma2:9b

- avg_precision: 0.850
- avg_recall: 0.950
- avg_f1: 0.883
- exact_match_accuracy: 0.750
- json_validity_rate: 1.000
- avg_generation_latency_seconds: 8.504

### How many customers do we have in total?

- expected_tables: ['customers']
- predicted_tables: ['customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 13.383

#### raw_response
```json
{
  "selected_tables": [
    "customers"
  ],
  "reasoning": "The user wants to know the total number of customers. The `customers` table directly stores customer data and is therefore the only table required to answer this question." ,
  "join_hints": []
} 
```

### How many customers are there in each state?

- expected_tables: ['customers']
- predicted_tables: ['customers', 'geolocation']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 8.407

#### raw_response
```json
{ "selected_tables": ["customers", "geolocation"],
"reasoning": "To answer 'How many customers are there in each state?', we need customer location data. \n\nThe 'customers' table provides customer details, including their state.  \n\nThe 'geolocation' table helps us map customer states to specific geographic locations if needed for further analysis or display."
   	  		   		      	,"join_hints": []}


```

### Can you break down orders by status?

- expected_tables: ['orders']
- predicted_tables: ['orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 7.250

#### raw_response
```json
{
  "selected_tables": [
    "orders" ],
  "reasoning": "The user wants to break down orders by status. The `orders` table directly contains order information including the `order_status` column, making it the only necessary table for answering this question."
    	   		   	   	 	,
  "join_hints": []
}


```

### How many delivered orders were placed in 2018?

- expected_tables: ['orders']
- predicted_tables: ['orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 7.494

#### raw_response
```json
{"selected_tables": ["orders"], "reasoning": "The `orders` table directly contains information about order status and delivery dates, which are necessary to determine the number of delivered orders in 2018.  Other tables like `order_items`, `order_reviews`, and `order_payments`  are not directly relevant to answering this question."

                , "join_hints": []}
```

### What's the average payment amount for each payment type?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.890

#### raw_response
```json
{
  "selected_tables": [
    "order_payments"
  ],
  "reasoning": "The `order_payments` table directly contains information about payment types and their values, making it the only necessary table to calculate the average payment amount for each type." ,
  "join_hints": [] }
```

### Show me the 5 most expensive order items.

- expected_tables: ['order_items']
- predicted_tables: ['order_items', 'orders']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 9.708

#### raw_response
```json
{
  "selected_tables": [
    "order_items",
    "orders" ] ,
  "reasoning": "To determine the 5 most expensive order items, we need information about individual items and their prices within orders.  \n\nThe `order_items` table directly stores this data with columns like `price`.  We may also need to join it with the `orders` table using `order_id` to ensure we're selecting items from complete orders."
  ,
"join_hints": [

 ]
} 
```

### What's the average review score overall?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.226

#### raw_response
```json
{
"selected_tables": [
  "order_reviews" ] ,
"reasoning": "The user question asks for the average review score overall. The `order_reviews` table stores review scores, making it the only necessary table to answer this question."
    	   			  	   	 	,
"join_hints": []
}
```

### How many 1-star reviews do we have?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.850

#### raw_response
```json
{"selected_tables": ["order_reviews"], "reasoning": "The `order_reviews` table directly contains information about review scores, making it the only necessary table to answer the question 'How many 1-star reviews do we have?'." , "join_hints": []} 
```

### How many sellers are there in each state?

- expected_tables: ['sellers']
- predicted_tables: ['sellers', 'geolocation']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 11.332

#### raw_response
```json
{"selected_tables": ["sellers", "geolocation"], "reasoning": "To answer the question 'How many sellers are there in each state?', we need information about both sellers and their states.  \n \n* **sellers** table directly contains seller data, including their state.\n* **geolocation** table provides state information linked to zip code prefixes (which could be used to infer a seller's state if the `seller_zip_code_prefix` in the `sellers` table is known). We don't need other tables as they are not directly related to answering this question."
    , "join_hints": []} 
```

### How many products are missing a category?

- expected_tables: ['products']
- predicted_tables: ['products']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.115

#### raw_response
```json
{"selected_tables": ["products"], "reasoning": "The question asks about products missing a category, directly referencing the 'product_category_name' column in the 'products' table. No other tables provide information relevant to product categories or missing categories."

   , "join_hints": []}
```

### How many qualified leads did we get each month in 2018?

- expected_tables: ['leads_qualified']
- predicted_tables: ['leads_qualified']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.715

#### raw_response
```json
{
  "selected_tables": [
    "leads_qualified" ],
  "reasoning": "The user asks about qualified leads, and the 'leads_qualified' table explicitly stores information about marketing qualified leads before conversion. The 'leads_closed' table focuses on closed sales leads, which is not directly relevant to the question." ,
  "join_hints": []
} 
```

### How many closed leads are in each business segment?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.818

#### raw_response
```json
{
  "selected_tables": [
    "leads_closed"
  ],
  "reasoning": "The `leads_closed` table directly contains information about closed leads and their business segments, making it the only table necessary to answer the user's question." ,
  "join_hints": []
} 
```

### How many orders came from customers in Sao Paulo?

- expected_tables: ['orders', 'customers']
- predicted_tables: ['customers', 'orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 11.445

#### raw_response
```json
{
  "selected_tables": [
    "customers", "orders"
  ],
  "reasoning": "To answer the question 'How many orders came from customers in Sao Paulo?', we need information about both the customer's location and the associated orders. \n\nThe `customers` table stores customer data, including their city. The `orders` table links to customers via a foreign key (customer_id), allowing us to identify orders placed by customers in Sao Paulo."
  ,
  "join_hints": [
    "JOIN customers ON orders.customer_id = customers.customer_id"
  ]
} 
```

### What's the total payment amount for canceled orders?

- expected_tables: ['orders', 'order_payments']
- predicted_tables: ['order_payments', 'orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 11.896

#### raw_response
```json
{
  "selected_tables": [
    "order_payments",
    "orders"
  ],
  "reasoning": "To determine the total payment amount for canceled orders, we need information about both payments made and the status of the orders. \n\nThe `order_payments` table stores payment records linked to individual orders through `order_id`. \n\nThe `orders` table provides the `order_status` column which can be used to filter for canceled orders."
  ,
  "join_hints": [
    "JOIN `order_payments` AND `orders` ON `order_payments`.`order_id` = `orders`.`order_id`"
  ]
} 
```

### What are the top 10 seller cities by seller count?

- expected_tables: ['sellers']
- predicted_tables: ['sellers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.903

#### raw_response
```json
{
"selected_tables": [
  "sellers" ],
"reasoning": "The user wants to know the top 10 seller cities by seller count. The `sellers` table directly contains information about sellers and their city, making it the only table necessary to answer the question." ,
 "join_hints": []
}
```

### What's the average freight cost by seller state?

- expected_tables: ['order_items', 'sellers']
- predicted_tables: ['sellers', 'order_items']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 11.541

#### raw_response
```json
{
  "selected_tables": [
    "sellers",
    "order_items"
  ],
  "reasoning": "To answer 'What's the average freight cost by seller state?', we need information about sellers and their associated freight costs. \n\nThe `sellers` table provides the seller's state, and the `order_items` table contains the freight cost for each order item, linked to a specific seller through the `seller_id` column."
  ,
  "join_hints": [
    "JOIN sellers ON order_items.seller_id = sellers.seller_id" ]
}


```

### Which English product categories have the most products?

- expected_tables: ['products', 'product_category_name_translation']
- predicted_tables: ['product_category_name_translation', 'products']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 11.102

#### raw_response
```json
{
 "selected_tables": [
  "product_category_name_translation",
  "products" ],
 "reasoning": "To determine which English product categories have the most products, we need information about both the product categories and the products themselves. \n\n* **product_category_name_translation**: This table provides the English names of the product categories, ensuring the results are in the desired language.\n * **products**:  This table contains the list of products and their associated categories, allowing us to count the number of products within each category."
   	 	    		    	 	 ,"join_hints": [ ]
}
```

### How many orders used voucher payments?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments', 'orders']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 12.990

#### raw_response
```json
{
 "selected_tables": [
  "order_payments",
  "orders"
 ],
 "reasoning": "To answer the question 'How many orders used voucher payments?', we need information about both the order and its payment type. \n\nThe `order_payments` table stores payment records for each order, including the `payment_type`. The `orders` table provides context about each order, such as unique identifiers (`order_id`).  A join between these tables on `order_id` would allow us to count orders with a specific payment type (e.g., 'voucher')." ,
 "join_hints": [
  "JOIN `order_payments` ON `order_payments`.`order_id` = `orders`.`order_id`"
 ]
}


```

### What's the average declared monthly revenue for closed leads that have a company?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.201

#### raw_response
```json
{
  "selected_tables": [
    "leads_closed" ], "reasoning": "The `leads_closed` table directly contains information about closed leads, their declared monthly revenue, and whether they have a company. This table provides all the necessary data to answer the user's question." , "join_hints": [] }
```

### What's each customer's age?

- expected_tables: []
- predicted_tables: ['customers']
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: True
- generation_latency_seconds: 4.805

#### raw_response
```json
{ "selected_tables": ["customers"], "reasoning": "The user wants to know each customer's age.  The 'customers' table is the only one that likely contains information about customer ages." , "join_hints": []} 
```

## Model: qwen3:8b

- avg_precision: 0.950
- avg_recall: 0.950
- avg_f1: 0.950
- exact_match_accuracy: 0.950
- json_validity_rate: 1.000
- avg_generation_latency_seconds: 5.634

### How many customers do we have in total?

- expected_tables: ['customers']
- predicted_tables: ['customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 8.551

#### raw_response
```json
{"selected_tables": ["customers"], "reasoning": "The question asks for the total number of customers, which is a simple count of distinct customer identities. The 'customers' table directly contains customer master data with a unique identifier (customer_id) and other geographic details. Since the question does not require any additional data about orders or reviews, the 'orders' and 'order_reviews' tables are not needed. The 'customers' table alone provides the necessary information to answer the question." ,"join_hints": []}


```

### How many customers are there in each state?

- expected_tables: ['customers']
- predicted_tables: ['customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.470

#### raw_response
```json
{"selected_tables": ["customers"], "reasoning": "The question asks for the number of customers in each state. The 'customers' table directly contains the 'customer_state' column needed to answer this question. No joins are required because the necessary data is already present in the 'customers' table alone." , "join_hints": []}


```

### Can you break down orders by status?

- expected_tables: ['orders']
- predicted_tables: ['orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.839

#### raw_response
```json
{"selected_tables": ["orders"], "reasoning": "The question asks to break down orders by status, which is directly addressed by the 'orders' table. This table contains the 'order_status' column, allowing us to categorize and analyze orders based on their status. The other tables (order_items, order_reviews, order_payments) are related to orders but do not contain status information and are not necessary for this specific query. No joins are required since the 'orders' table alone provides the needed data." ,"join_hints": []}

```

### How many delivered orders were placed in 2018?

- expected_tables: ['orders']
- predicted_tables: ['orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.448

#### raw_response
```json
{"selected_tables": ["orders"], "reasoning": "The question asks for the count of delivered orders in 2018. The 'orders' table contains the necessary information including order status and delivery dates. The 'order_delivered_customer_date' column indicates when the order was delivered. By filtering orders where this date falls within 2018 and the order_status is 'delivered', we can determine the answer. Other tables like 'order_items', 'order_reviews', and 'order_payments' do not directly provide delivery status or dates and are not needed for this specific query." ,"join_hints": []}


```

### What's the average payment amount for each payment type?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.908

#### raw_response
```json
{"selected_tables": ["order_payments"], "reasoning": "The question asks for the average payment amount per payment type. The order_payments table contains payment_value (amount) and payment_type, which are directly needed. The leads_closed table has an average field but it's related to revenue, not payment amounts. The order_payments table is the only one with payment type and value data. No joins are needed as all required data is in order_payments." ,"join_hints": []}

```

### Show me the 5 most expensive order items.

- expected_tables: ['order_items']
- predicted_tables: ['order_items']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.370

#### raw_response
```json
{"selected_tables": ["order_items"], "reasoning": "The question asks for the 5 most expensive order items. The order_items table contains the 'price' column which directly relates to the cost of each item. Since the user is interested in item-level pricing and there are no other tables that track product prices or item costs, the order_items table alone is sufficient. No joins are needed as the necessary data is already present in this table." ,"join_hints": []}


```

### What's the average review score overall?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.377

#### raw_response
```json
{"selected_tables": ["order_reviews"], "reasoning": "The question asks for the average review score overall, which is directly related to the 'order_reviews' table. This table contains the 'review_score' column needed to calculate the average. The 'leads_closed' table is not relevant as it pertains to sales leads and business segments, not customer reviews or scores." ,"join_hints": []}


```

### How many 1-star reviews do we have?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 3.731

#### raw_response
```json
{"selected_tables": ["order_reviews"], "reasoning": "The question asks for the count of 1-star reviews. The order_reviews table contains review_score which directly indicates the star rating. Since there's no need for joins (no foreign keys) and it's the only relevant table, we can directly count entries where review_score = 1." , "join_hints": []}


```

### How many sellers are there in each state?

- expected_tables: ['sellers']
- predicted_tables: ['sellers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.518

#### raw_response
```json
{"selected_tables": ["sellers"], "reasoning": "The question asks for the number of sellers in each state. The 'sellers' table directly contains seller_state information and is the most relevant table. No joins are needed because the table already has the necessary data to answer the question." , "join_hints": []}


```

### How many products are missing a category?

- expected_tables: ['products']
- predicted_tables: ['products']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.793

#### raw_response
```json
{"selected_tables": ["products"], "reasoning": "The question asks for the count of products missing a category. The 'products' table contains product information including 'product_category_name', which is likely the category identifier. Since the question is about products and their categories, the 'products' table alone is sufficient to determine which products lack a category. The 'product_category_name_translation' table is related to categories but not necessary for counting missing categories, as the 'products' table directly contains the category field." ,"join_hints": []}


```

### How many qualified leads did we get each month in 2018?

- expected_tables: ['leads_qualified']
- predicted_tables: ['leads_qualified']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.115

#### raw_response
```json
{"selected_tables": ["leads_qualified"], "reasoning": "The question asks about the number of qualified leads each month in 2018. The leads_qualified table directly tracks marketing qualified leads, which aligns with the term 'qualified leads' in the question. It contains the first_contact_date column necessary for monthly aggregation. The leads_closed table focuses on closed sales leads and includes won_date, which is not relevant for counting qualified leads over time. Since the question does not mention conversion or closed deals, leads_closed is not needed. The leads_qualified table alone provides the required data without requiring joins." ,"join_hints": []}

```

### How many closed leads are in each business segment?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.920

#### raw_response
```json
{"selected_tables": ["leads_closed"], "reasoning": "The question asks for the count of closed leads in each business segment. The 'leads_closed' table directly contains the 'business_segment' column and represents closed leads, which matches the query. The 'leads_qualified' table is for marketing qualified leads, not closed leads, so it is not needed. No joins are required since the necessary data is already in 'leads_closed'."

, "join_hints": []}


```

### How many orders came from customers in Sao Paulo?

- expected_tables: ['orders', 'customers']
- predicted_tables: ['orders', 'customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.828

#### raw_response
```json
{"selected_tables": ["orders", "customers"], "reasoning": "The question asks for the number of orders from customers in Sao Paulo. The 'orders' table contains order data including customer_id, which is needed to link to the 'customers' table. The 'customers' table has customer_city information, specifically Sao Paulo. By joining these two tables on customer_id, we can filter orders where customer_city is 'Sao Paulo' and count them. Other tables like order_reviews, order_items, order_payments are not directly relevant to the customer city information and thus are excluded." ,"join_hints": ["orders.customer_id = customers.customer_id"]}

```

### What's the total payment amount for canceled orders?

- expected_tables: ['orders', 'order_payments']
- predicted_tables: ['order_payments', 'orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.258

#### raw_response
```json
{"selected_tables": ["order_payments", "orders"], "reasoning": "The question asks for the total payment amount for canceled orders. The 'orders' table contains the order status, including canceled orders. The 'order_payments' table has payment values per order. To get the total payment amount for canceled orders, we need to join these two tables on order_id and filter orders with order_status = 'canceled'. The 'order_payments' table is necessary for payment amounts, and 'orders' is needed to identify canceled orders.", "join_hints": ["orders.order_id = order_payments.order_id"]}


```

### What are the top 10 seller cities by seller count?

- expected_tables: ['sellers']
- predicted_tables: ['sellers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.982

#### raw_response
```json
{"selected_tables": ["sellers"], "reasoning": "The question asks for the top 10 seller cities by seller count. The 'sellers' table directly contains the necessary seller_city information and seller_id. Since the question is about counting sellers per city, no joins with other tables are required. The other tables (leads_closed, order_items, etc.) are not directly relevant to counting seller cities and would not contribute to the answer without additional joins that are not indicated in the schema." ,"join_hints": []}

```

### What's the average freight cost by seller state?

- expected_tables: ['order_items', 'sellers']
- predicted_tables: ['sellers', 'order_items']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.334

#### raw_response
```json
{"selected_tables": ["sellers", "order_items"], "reasoning": "The question asks for the average freight cost by seller state. The 'order_items' table contains the freight_value column, which is necessary for calculating the average freight cost. The 'sellers' table provides the seller_state information. These two tables are directly relevant as they contain the required data fields. There is no need to include other tables since they do not contribute to the calculation of average freight cost by seller state." , "join_hints": ["order_items.seller_id = sellers.seller_id"]}

```

### Which English product categories have the most products?

- expected_tables: ['products', 'product_category_name_translation']
- predicted_tables: ['products', 'product_category_name_translation']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.753

#### raw_response
```json
{"selected_tables": ["products", "product_category_name_translation"], "reasoning": "The question asks about English product categories with the most products. The 'products' table contains product category names, and the 'product_category_name_translation' table provides the English translations. These two tables together allow counting products per English category. No other tables are needed as they don't provide category data or product counts." , "join_hints": ["products.product_category_name = product_category_name_translation.product_category_name"]}

```

### How many orders used voucher payments?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 6.097

#### raw_response
```json
{"selected_tables": ["order_payments"], "reasoning": "The question asks about orders that used voucher payments. The 'order_payments' table directly contains payment_type information, which is critical for identifying voucher payments. The 'orders' table alone does not have payment details. While 'order_payments' is the only table with payment_type, it does not have order status or other order details, but the question only requires counting orders with voucher payments. No joins are needed since the 'order_payments' table already contains the necessary payment information per order." , "join_hints": []}

```

### What's the average declared monthly revenue for closed leads that have a company?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.000

#### raw_response
```json
{"selected_tables": ["leads_closed"], "reasoning": "The question asks for the average declared monthly revenue for closed leads with a company. The leads_closed table contains the necessary columns: declared_monthly_revenue (for revenue) and has_company (to filter leads with a company). The other table, leads_qualified, does not have revenue data and is not directly related to closed leads. No joins are needed since all required data is in leads_closed." ,"join_hints": []}

```

### What's each customer's age?

- expected_tables: []
- predicted_tables: ['customers']
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: True
- generation_latency_seconds: 5.394

#### raw_response
```json
{"selected_tables": ["customers"], "reasoning": "The question asks for each customer's age. The 'customers' table contains customer master data, including identity and geography information. However, it does not include an 'age' column. The other tables (orders, order_reviews) also do not contain age information. Therefore, none of the provided tables contain the required data to answer the question. The 'customers' table is the only one related to customers, but it lacks the age field." ,"join_hints": []}


```

## Model: qwen3.5:4b

- avg_precision: 0.000
- avg_recall: 0.000
- avg_f1: 0.000
- exact_match_accuracy: 0.050
- json_validity_rate: 0.000
- avg_generation_latency_seconds: 11.760

### How many customers do we have in total?

- expected_tables: ['customers']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 12.327

#### raw_response
```json

```

### How many customers are there in each state?

- expected_tables: ['customers']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 10.614

#### raw_response
```json

```

### Can you break down orders by status?

- expected_tables: ['orders']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 7.183

#### raw_response
```json

```

### How many delivered orders were placed in 2018?

- expected_tables: ['orders']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 10.506

#### raw_response
```json

```

### What's the average payment amount for each payment type?

- expected_tables: ['order_payments']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 5.952

#### raw_response
```json

```

### Show me the 5 most expensive order items.

- expected_tables: ['order_items']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 61.192

#### raw_response
```json

```

### What's the average review score overall?

- expected_tables: ['order_reviews']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 6.973

#### raw_response
```json

```

### How many 1-star reviews do we have?

- expected_tables: ['order_reviews']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 5.227

#### raw_response
```json

```

### How many sellers are there in each state?

- expected_tables: ['sellers']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 11.546

#### raw_response
```json

```

### How many products are missing a category?

- expected_tables: ['products']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 5.260

#### raw_response
```json

```

### How many qualified leads did we get each month in 2018?

- expected_tables: ['leads_qualified']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 14.198

#### raw_response
```json

```

### How many closed leads are in each business segment?

- expected_tables: ['leads_closed']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 7.097

#### raw_response
```json

```

### How many orders came from customers in Sao Paulo?

- expected_tables: ['orders', 'customers']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 9.751

#### raw_response
```json

```

### What's the total payment amount for canceled orders?

- expected_tables: ['orders', 'order_payments']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 7.408

#### raw_response
```json

```

### What are the top 10 seller cities by seller count?

- expected_tables: ['sellers']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 9.385

#### raw_response
```json

```

### What's the average freight cost by seller state?

- expected_tables: ['order_items', 'sellers']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 9.958

#### raw_response
```json

```

### Which English product categories have the most products?

- expected_tables: ['products', 'product_category_name_translation']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 8.849

#### raw_response
```json

```

### How many orders used voucher payments?

- expected_tables: ['order_payments']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 8.420

#### raw_response
```json

```

### What's the average declared monthly revenue for closed leads that have a company?

- expected_tables: ['leads_closed']
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: False
- generation_latency_seconds: 7.730

#### raw_response
```json

```

### What's each customer's age?

- expected_tables: []
- predicted_tables: []
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: True
- valid_json: False
- generation_latency_seconds: 15.632

#### raw_response
```json

```

## Model: llama3.2:latest

- avg_precision: 0.692
- avg_recall: 0.950
- avg_f1: 0.775
- exact_match_accuracy: 0.450
- json_validity_rate: 1.000
- avg_generation_latency_seconds: 3.892

### How many customers do we have in total?

- expected_tables: ['customers']
- predicted_tables: ['customers', 'orders']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 6.850

#### raw_response
```json
{ "selected_tables": [ "customers", "orders" ], "reasoning":
    "We need to select customers from the 'customers' table, as it directly answers the user's question. The 'orders' table is also necessary because it contains the customer_id foreign key that links each order to its corresponding customer in the 'customers' table." ,
    "join_hints": [
        "Joining on the matching term 'customer' and using the 'customer_id' foreign key between orders and customers."
    ]
}
```

### How many customers are there in each state?

- expected_tables: ['customers']
- predicted_tables: ['customers', 'geolocation', 'orders']
- precision: 0.333
- recall: 1.000
- f1: 0.500
- exact_match: False
- valid_json: True
- generation_latency_seconds: 6.182

#### raw_response
```json
{
  "selected_tables": [
    "customers",
    "geolocation",
    "orders"
  ],
  "reasoning": "To answer the user question, we need to know the number of customers in each state. The 'customers' table provides this information directly through its 'customer_state' column. Additionally, the 'geolocation' table can help us join with the 'customers' table on a shared business entity (state), and the 'orders' table is required because it contains the customer_id foreign key that links to customers table. This minimal set of tables enables us to filter by state and count the number of customers in each state."

  , "join_hints": [
    "join geolocation and customers on geolocation_state = customers.customer_state",
    "join orders with customers on orders.customer_id = customers.customer_id"
  ]
}
```

### Can you break down orders by status?

- expected_tables: ['orders']
- predicted_tables: ['orders', 'order_payments']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 3.278

#### raw_response
```json
{ "selected_tables": ["orders", "order_payments"], "reasoning": "To break down orders by status, we need to analyze the order lifecycle (status) and payment records. The 'orders' table provides the necessary information about order statuses, while the 'order_payments' table offers insights into payment records." , "join_hints": ["JOIN orders ON orders.order_id = order_payments.order_id"] }
```

### How many delivered orders were placed in 2018?

- expected_tables: ['orders']
- predicted_tables: ['orders', 'order_delivered_carrier_date']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 4.746

#### raw_response
```json
{ "selected_tables": ["orders", "order_delivered_carrier_date"], "reasoning":
"The 'orders' table is necessary to answer the user's question because it contains information about order lifecycle, including the delivery date. The 'order_delivered_customer_date' column specifically provides the date when the order was delivered to the customer. Since we are only interested in delivered orders placed in 2018, this two-table combination can provide the required information by filtering the 'orders' table on a suitable date range." , "join_hints": ["JOIN orders ON orders.order_id = orders.order_delivered_carrier_date"]}
  		   
```

### What's the average payment amount for each payment type?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 2.414

#### raw_response
```json
{ "selected_tables": ["order_payments"], "reasoning": "To find the average payment amount for each payment type, we need to analyze payment records per order. The 'order_payments' table contains all necessary information about payments made by customers on specific orders." , "join_hints": []}
```

### Show me the 5 most expensive order items.

- expected_tables: ['order_items']
- predicted_tables: ['orders', 'order_items']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 3.471

#### raw_response
```json
{ "selected_tables": ["orders", "order_items"],

    "reasoning": "The orders table is necessary to answer the user question as it contains information about the order lifecycle and purchase date. The order_items table is also necessary as it provides information about the individual items within each order, including their prices and product IDs.",

    "join_hints": ["Join the orders table with the order_items table on the order_id column."]}
```

### What's the average review score overall?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 1.844

#### raw_response
```json
{ "selected_tables": ["order_reviews"] , "reasoning":"order_reviews contains review scores and review timing, which can be used to calculate the average review score." , "join_hints":[] }
```

### How many 1-star reviews do we have?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 1.938

#### raw_response
```json
{ "selected_tables": ["order_reviews"], "reasoning": "The order_reviews table is necessary to answer the user's question because it contains review scores, making it possible to filter 1-star reviews." , "join_hints": [] }
```

### How many sellers are there in each state?

- expected_tables: ['sellers']
- predicted_tables: ['sellers', 'geolocation']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 5.188

#### raw_response
```json
{
  "selected_tables": [
    "sellers",
    "geolocation"
  ],
  "reasoning": "To answer the user question, we need to know the number of sellers in each state. The 'sellers' table contains seller master data with relevant geography information (city and state), making it a primary source for this query. Additionally, the 'geolocation' table provides more specific state-level geography, which can be used to filter and count sellers by state. The two tables are joined on their shared business entities: seller_state and geolocation_state."
  ,"join_hints": [
    "sellers.seller_state = geolocation.geolocation_state"
  ]
}
```

### How many products are missing a category?

- expected_tables: ['products']
- predicted_tables: ['products', 'product_category_name_translation']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 4.674

#### raw_response
```json
{ "selected_tables": [
  "products",
  "product_category_name_translation"
] , "reasoning":
"Tables 'products' and 'product_category_name_translation' are selected to answer the user question. The 'products' table is necessary because it contains information about product categories, which directly relates to the user question. The 'product_category_name_translation' table is selected as a foreign key lookup table to provide English-readable labels for product categories, supporting accurate category analysis in the context of the question." , "join_hints": [
  "products.product_category_name = product_category_name_translation.product_category_name_english"
] }
```

### How many qualified leads did we get each month in 2018?

- expected_tables: ['leads_qualified']
- predicted_tables: ['leads_qualified', 'leads_closed']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 3.961

#### raw_response
```json
{ "selected_tables": [ "leads_qualified", "leads_closed" ], "reasoning": "To answer the user question, we need to find qualified leads in 2018. The 'leads_qualified' table has a first_contact_date column that can be used to filter by month and year. The 'leads_closed' table is not necessary for this specific query, but it's included as part of the original task information." , "join_hints": [ "leads_qualified.mql_id = leads_closed.mql_id" ] }
```

### How many closed leads are in each business segment?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 1.181

#### raw_response
```json
{ "selected_tables": ["leads_closed"] , "reasoning": "" , "join_hints": [] }
```

### How many orders came from customers in Sao Paulo?

- expected_tables: ['orders', 'customers']
- predicted_tables: ['orders', 'customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.131

#### raw_response
```json
{ "selected_tables": [ "orders", "customers" ], "reasoning": "The 'orders' table provides the necessary data to answer the user question, while the 'customers' table is required to filter orders by customer from Sao Paulo. The join condition between these two tables can be inferred based on their common column 'customer_id'. This selection minimizes the number of tables needed while still providing sufficient data for the task." , "join_hints": [ "(orders.customer_id, customers.customer_id)"] }
```

### What's the total payment amount for canceled orders?

- expected_tables: ['orders', 'order_payments']
- predicted_tables: ['orders', 'order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 3.868

#### raw_response
```json
{ "selected_tables": ["orders", "order_payments"], "reasoning": "To answer the user question, we need to find the total payment amount for canceled orders. The 'orders' table provides the necessary order information, including status. We can use this to filter out non-canceled orders. The 'order_payments' table contains payment records per order, which are relevant for calculating the total payment amount." , "join_hints": ["orders = orders.join(o_payments.on(order_id))"] }
```

### What are the top 10 seller cities by seller count?

- expected_tables: ['sellers']
- predicted_tables: ['sellers', 'leads_closed']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 3.601

#### raw_response
```json
{ "selected_tables": ["sellers", "leads_closed"], "reasoning": "To answer the user's question about top 10 seller cities by seller count, we need to join sellers table with leads_closed table. The joins will be on 'seller_id' column in both tables since it is a shared business entity.", "join_hints": ["JOIN leads_closed ON leads_closed.seller_id = sellers.seller_id"] }
```

### What's the average freight cost by seller state?

- expected_tables: ['order_items', 'sellers']
- predicted_tables: ['sellers', 'order_items']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.208

#### raw_response
```json
{
  "selected_tables": [
    "sellers",
    "order_items"
  ],
  "reasoning": "The user question requires calculating average freight cost by seller state. The 'sellers' table contains seller state information, while the 'order_items' table contains freight cost information related to sellers. Joining these tables on the 'seller_id' column will allow us to calculate the average freight cost for each seller state.",
  "join_hints": [
    "Join sellers and order_items on seller_id"
  ]
}
```

### Which English product categories have the most products?

- expected_tables: ['products', 'product_category_name_translation']
- predicted_tables: ['products', 'product_category_name_translation']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 5.219

#### raw_response
```json
{
    "selected_tables": [
        "products",
        "product_category_name_translation"
    ],
    "reasoning":
        "To answer the user question about English product categories with the most products, we need to know the product category names and their corresponding counts. The 'products' table contains relevant information on product categories and their quantities. The 'product_category_name_translation' table is necessary for mapping Portuguese product category names to English-readable labels, ensuring consistency in our analysis."
    ,
        "join_hints":
            [
                "Select products.product_category_name from products INNER JOIN product_category_name_translation ON products.product_category_name = product_category_name_translation.product_category_name_english GROUP BY product_category_name"
            ]
}
```

### How many orders used voucher payments?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments', 'orders']
- precision: 0.500
- recall: 1.000
- f1: 0.667
- exact_match: False
- valid_json: True
- generation_latency_seconds: 5.575

#### raw_response
```json
{
  "selected_tables": [
    "order_payments",
    "orders"
  ],
  "reasoning": "To answer the user question, we need to know how many orders used voucher payments. The order_payments table is directly related to this question as it contains payment records per order and includes information about payment type, installments, and payment value. The orders table is also necessary as it provides context for the order lifecycle, purchase date, approval date, delivery dates, status, and customer-level order analysis. Joining these two tables on the 'order_id' column will provide the required information."
  ,
  "join_hints": [
    "Join the order_payments and orders tables on the 'order_id' column to get the required information."
  ]
}
```

### What's the average declared monthly revenue for closed leads that have a company?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 2.152

#### raw_response
```json
{ "selected_tables": ["leads_closed"], "reasoning": "The 'leads_closed' table directly contains the required data about declared monthly revenue. It is the smallest sufficient subset of tables to answer the user's question." , "join_hints": []}
```

### What's each customer's age?

- expected_tables: []
- predicted_tables: ['customers', 'orders']
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: True
- generation_latency_seconds: 3.358

#### raw_response
```json
{ "selected_tables": [ "customers", "orders" ], "reasoning": "To answer the user question, we need customer data (age) and a connection to orders. The customers table contains customer_id, which is also present in orders as a foreign key to customer_id. Therefore, the minimal schema for this query would be customers and orders." , "join_hints": [ "customers.customer_id = orders.customer_id" ] }
```

## Model: gpt-4.1

- avg_precision: 0.950
- avg_recall: 0.950
- avg_f1: 0.950
- exact_match_accuracy: 0.950
- json_validity_rate: 1.000
- avg_generation_latency_seconds: 2.694

### How many customers do we have in total?

- expected_tables: ['customers']
- predicted_tables: ['customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.949

#### raw_response
```json
{
  "selected_tables": [
    "customers"
  ],
  "reasoning": "The question asks for the total number of customers. All unique customer identities are stored in the customers table, which contains all necessary data to answer this question. There is no need to reference orders or order_reviews, as they do not provide additional customer records beyond what is already in the customers table.",
  "join_hints": []
}
```

### How many customers are there in each state?

- expected_tables: ['customers']
- predicted_tables: ['customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 2.363

#### raw_response
```json
{"selected_tables":["customers"],"reasoning":"The question asks for the number of customers in each state. The 'customers' table directly provides customer records and includes both customer identity and state information. No other table is required because state is already a column in this table, and customer counts can be aggregated from this data alone.","join_hints":[]}
```

### Can you break down orders by status?

- expected_tables: ['orders']
- predicted_tables: ['orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 2.662

#### raw_response
```json
{
  "selected_tables": ["orders"],
  "reasoning": "The question asks for a breakdown of orders by status. The 'orders' table contains the 'order_status' column, which directly provides the information needed to categorize and count orders by their status. No other tables are necessary, as they do not contain status information or are not required for this aggregation.",
  "join_hints": []
}
```

### How many delivered orders were placed in 2018?

- expected_tables: ['orders']
- predicted_tables: ['orders']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.712

#### raw_response
```json
{
  "selected_tables": ["orders"],
  "reasoning": "The question asks for the count of delivered orders placed in 2018. All necessary information—order status (to know if it's delivered), the order purchase date (to filter for 2018), and order identifiers—resides in the 'orders' table. No information from order items, reviews, or payments is required.",
  "join_hints": []
}
```

### What's the average payment amount for each payment type?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 3.478

#### raw_response
```json
{"selected_tables": ["order_payments"], "reasoning": "The question asks for the average payment amount by payment type. The 'order_payments' table contains all required fields: 'payment_type' and 'payment_value'. No information from 'leads_closed' is needed, and there are no relevant join conditions since everything can be computed from 'order_payments' alone.", "join_hints": []}
```

### Show me the 5 most expensive order items.

- expected_tables: ['order_items']
- predicted_tables: ['order_items']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 4.710

#### raw_response
```json
{
  "selected_tables": ["order_items"],
  "reasoning": "The question asks for the 5 most expensive order items. The 'order_items' table contains item-level data, including the price of each item, so it alone is sufficient to retrieve the 5 most expensive order items by price. No other tables are needed, as we do not require payment, review, or order-level details.",
  "join_hints": []
}
```

### What's the average review score overall?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 1.668

#### raw_response
```json
{"selected_tables":["order_reviews"],"reasoning":"The user asks for the average review score overall. All relevant information (review scores) is contained in the 'order_reviews' table. Other candidate tables do not track review scores or review-related data, so they are not needed.","join_hints":[]}
```

### How many 1-star reviews do we have?

- expected_tables: ['order_reviews']
- predicted_tables: ['order_reviews']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 1.197

#### raw_response
```json
{"selected_tables":["order_reviews"],"reasoning":"The question specifically asks for the number of 1-star reviews. All relevant information (review scores) is contained in the order_reviews table; no other tables are needed to determine this count.","join_hints":[]}
```

### How many sellers are there in each state?

- expected_tables: ['sellers']
- predicted_tables: ['sellers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 1.663

#### raw_response
```json
{
  "selected_tables": ["sellers"],
  "reasoning": "The question asks for the number of sellers in each state. All required information (seller identity and state) is directly available in the 'sellers' table, which contains both the seller_id and seller_state columns. No other table is necessary to answer this aggregation question.",
  "join_hints": []
}
```

### How many products are missing a category?

- expected_tables: ['products']
- predicted_tables: ['products']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 2.703

#### raw_response
```json
{"selected_tables":["products"],"reasoning":"The question asks for the number of products missing a category. All necessary information (the presence or absence of a product_category_name for each product) is contained within the products table. No other tables are required, as we do not need category translations or sales/order data.","join_hints":[]}
```

### How many qualified leads did we get each month in 2018?

- expected_tables: ['leads_qualified']
- predicted_tables: ['leads_qualified']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 1.877

#### raw_response
```json
{"selected_tables":["leads_qualified"],"reasoning":"The user is asking for the number of 'qualified leads' acquired each month in 2018. The leads_qualified table captures marketing qualified leads, with the relevant first_contact_date field allowing monthly aggregation. The leads_closed table is not needed as it tracks leads that converted to sellers, not the initial qualified stage.","join_hints":[]}
```

### How many closed leads are in each business segment?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 2.355

#### raw_response
```json
{"selected_tables":["leads_closed"],"reasoning":"The user is asking for the count of closed leads in each business segment. The leads_closed table contains both the closed lead records and their associated business_segment field, which is directly relevant. The leads_qualified table contains only pre-conversion leads and has no business_segment or closure information, so it is not necessary for this question.","join_hints":[]}
```

### How many orders came from customers in Sao Paulo?

- expected_tables: ['orders', 'customers']
- predicted_tables: ['orders', 'customers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 3.482

#### raw_response
```json
{
  "selected_tables": ["orders", "customers"],
  "reasoning": "To find how many orders came from customers in Sao Paulo, we need to identify customer locations (from the customers table) and count the corresponding orders (from the orders table). No other tables are required, as the rest do not add information about customer city or order records.",
  "join_hints": ["orders.customer_id = customers.customer_id"]
}
```

### What's the total payment amount for canceled orders?

- expected_tables: ['orders', 'order_payments']
- predicted_tables: ['orders', 'order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 2.037

#### raw_response
```json
{
  "selected_tables": ["orders", "order_payments"],
  "reasoning": "To determine the total payment amount for canceled orders, we need to identify orders with status 'canceled' (from the orders table) and then sum the payment values for those orders (from the order_payments table). Both tables are necessary, as the payments table alone does not contain order status, and the orders table alone does not contain payment information.",
  "join_hints": ["orders.order_id = order_payments.order_id"]
}
```

### What are the top 10 seller cities by seller count?

- expected_tables: ['sellers']
- predicted_tables: ['sellers']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 1.443

#### raw_response
```json
{"selected_tables":["sellers"],"reasoning":"The question asks for the top 10 seller cities by seller count. The 'sellers' table contains the seller's city information and can be used to count the number of sellers in each city. No other table is needed because seller city and seller identity are fully contained here.","join_hints":[]}
```

### What's the average freight cost by seller state?

- expected_tables: ['order_items', 'sellers']
- predicted_tables: ['sellers', 'order_items']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 2.763

#### raw_response
```json
{
  "selected_tables": [
    "sellers",
    "order_items"
  ],
  "reasoning": "To compute the average freight cost by seller state, we need to know the freight cost associated with each seller (found in order_items as 'freight_value'), and the state information for each seller (found in sellers as 'seller_state'). We join these tables via the 'seller_id', which is a shared business entity between both tables.",
  "join_hints": [
    "order_items.seller_id = sellers.seller_id"
  ]
}
```

### Which English product categories have the most products?

- expected_tables: ['products', 'product_category_name_translation']
- predicted_tables: ['products', 'product_category_name_translation']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 2.660

#### raw_response
```json
{
  "selected_tables": [
    "products",
    "product_category_name_translation"
  ],
  "reasoning": "To determine which English product categories have the most products, we need to count the number of products per category using the 'products' table. The 'product_category_name_translation' table is needed to provide the English translation of the product category names. Other tables do not contribute to identifying product categories or their English names and can be excluded.",
  "join_hints": [
    "products.product_category_name = product_category_name_translation.product_category_name"
  ]
}
```

### How many orders used voucher payments?

- expected_tables: ['order_payments']
- predicted_tables: ['order_payments']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 3.174

#### raw_response
```json
{
  "selected_tables": ["order_payments"],
  "reasoning": "The question asks for the number of orders that used voucher payments. The order_payments table records the payment types used per order, making it sufficient to answer how many orders had voucher payments. No additional information from other tables is needed since the identification of voucher payments and the related order IDs is handled within this table.",
  "join_hints": []
}
```

### What's the average declared monthly revenue for closed leads that have a company?

- expected_tables: ['leads_closed']
- predicted_tables: ['leads_closed']
- precision: 1.000
- recall: 1.000
- f1: 1.000
- exact_match: True
- valid_json: True
- generation_latency_seconds: 1.946

#### raw_response
```json
{
  "selected_tables": ["leads_closed"],
  "reasoning": "The question asks for the average declared monthly revenue of closed leads that have a company. The 'leads_closed' table includes all necessary information: it records closed leads, the 'has_company' column indicates if the lead has a company, and 'declared_monthly_revenue' provides the revenue data to compute the average. No other tables are required since all relevant data are contained here.",
  "join_hints": []
}
```

### What's each customer's age?

- expected_tables: []
- predicted_tables: ['customers']
- precision: 0.000
- recall: 0.000
- f1: 0.000
- exact_match: False
- valid_json: True
- generation_latency_seconds: 2.045

#### raw_response
```json
{"selected_tables":["customers"],"reasoning":"The user asks for each customer's age. The 'customers' table is the only table directly related to customers; however, it does not contain an 'age' or similar attribute based on the schema provided. Still, if any demographic or personal information (such as date of birth or age) were to be present, it would logically be in the 'customers' table. No other table contains or relates to information about customer age.","join_hints":[]}
```
