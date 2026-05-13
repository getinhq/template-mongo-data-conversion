import pytest
from convert import transform_to_mongo
import mongomock

def test_transform_to_mongo():
    sql_rows = [
        {"customer_id": 1, "customer_name": "Alice", "order_id": 101, "order_date": "2025-01-01", "product_id": 5, "quantity": 2},
        {"customer_id": 1, "customer_name": "Alice", "order_id": 101, "order_date": "2025-01-01", "product_id": 6, "quantity": 1},
        {"customer_id": 1, "customer_name": "Alice", "order_id": 102, "order_date": "2025-02-01", "product_id": 5, "quantity": 1},
        {"customer_id": 2, "customer_name": "Bob", "order_id": 201, "order_date": "2025-01-15", "product_id": 7, "quantity": 4}
    ]
    
    docs = transform_to_mongo(sql_rows)
    assert isinstance(docs, list), "Expected a list of documents"
    assert len(docs) > 0, "Returned list is empty"
    
    # Test inserting them into mongomock
    client = mongomock.MongoClient()
    db = client.testdb
    collection = db.customers
    
    collection.insert_many(docs)
        
    assert collection.count_documents({}) == 2, f"Expected 2 customers, got {collection.count_documents({})}"
    
    alice = collection.find_one({"customer_id": 1})
    assert alice is not None, "Alice not found"
    assert alice["customer_name"] == "Alice"
    assert len(alice.get("orders", [])) == 2, "Alice should have 2 orders"
    
    # Check order 101
    order_101 = next((o for o in alice["orders"] if o["order_id"] == 101), None)
    assert order_101 is not None, "Order 101 not found"
    assert len(order_101.get("items", [])) == 2, "Order 101 should have 2 items"
    
    bob = collection.find_one({"customer_id": 2})
    assert len(bob.get("orders", [])) == 1, "Bob should have 1 order"
