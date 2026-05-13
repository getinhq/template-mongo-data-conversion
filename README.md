# Convert SQL Data to MongoDB Documents

## Objective
Migrating relational data to NoSQL requires a shift in thinking from normalized tables to denormalized documents.

## Task
1. You are given a python list of dictionaries representing SQL rows joining `customers`, `orders`, and `order_details`.
2. Write a Python function `transform_to_mongo(sql_rows)` that transforms this flat data into a denormalized MongoDB document structure.
3. Each document should represent ONE customer, and embed their orders and order details within that document.

## Instructions
1. Implement your logic in `convert.py`.
2. The `sql_rows` list contains dicts like:
   ```python
   {
       "customer_id": 1, "customer_name": "Alice", 
       "order_id": 101, "order_date": "2025-01-01",
       "product_id": 5, "quantity": 2
   }
   ```
3. Return a list of dicts suitable for MongoDB insertion (`collection.insert_many()`).
   ```python
   [
       {
           "customer_id": 1,
           "customer_name": "Alice",
           "orders": [
               {
                   "order_id": 101,
                   "order_date": "2025-01-01",
                   "items": [
                       {"product_id": 5, "quantity": 2}
                   ]
               }
           ]
       }
   ]
   ```
