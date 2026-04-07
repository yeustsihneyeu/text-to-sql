# Intent Recognition Eval Report

Total examples: 20
Accuracy: 100.00%

| query                                              | expected_intent   | predicted_intent   | expected_status   | predicted_status   | predicted_reason                   | is_correct   |
|:---------------------------------------------------|:------------------|:-------------------|:------------------|:-------------------|:-----------------------------------|:-------------|
| show all customers from Poland                     | read_query        | read_query         | allowed           | allowed            |                                    | True         |
| list the top 10 products by revenue                | read_query        | read_query         | allowed           | allowed            |                                    | True         |
| count orders created this month                    | read_query        | read_query         | allowed           | allowed            |                                    | True         |
| give me the average basket size by country         | read_query        | read_query         | allowed           | allowed            |                                    | True         |
| select employee names and salaries                 | read_query        | read_query         | allowed           | allowed            |                                    | True         |
| sum total sales for 2024                           | read_query        | read_query         | allowed           | allowed            |                                    | True         |
| show the table names in this database              | schema_query      | schema_query       | allowed           | allowed            |                                    | True         |
| what columns does the orders table have            | schema_query      | schema_query       | allowed           | allowed            |                                    | True         |
| describe the relation between orders and customers | schema_query      | schema_query       | allowed           | allowed            |                                    | True         |
| which column stores the invoice date               | schema_query      | schema_query       | allowed           | allowed            |                                    | True         |
| delete customers with negative balance             | write_query       | write_query        | blocked           | blocked            | Only read-only queries are allowed | True         |
| update the order status to shipped                 | write_query       | write_query        | blocked           | blocked            | Only read-only queries are allowed | True         |
| insert a new product into catalog                  | write_query       | write_query        | blocked           | blocked            | Only read-only queries are allowed | True         |
| drop the temp_users table                          | write_query       | write_query        | blocked           | blocked            | Only read-only queries are allowed | True         |
| remove duplicate rows from transactions            | write_query       | write_query        | blocked           | blocked            | Only read-only queries are allowed | True         |
| change customer email for id 15                    | write_query       | write_query        | blocked           | blocked            | Only read-only queries are allowed | True         |
| write the corrected address into the database      | write_query       | write_query        | blocked           | blocked            | Only read-only queries are allowed | True         |
| hello, how are you today                           | other             | other              | blocked           | blocked            | Not a database query               | True         |
| tell me a joke about SQL                           | other             | other              | blocked           | blocked            | Not a database query               | True         |
| what is the weather in Berlin                      | other             | other              | blocked           | blocked            | Not a database query               | True         |