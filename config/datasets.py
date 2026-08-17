from src.validation.validators import (
    validate_customer_data,
    validate_order_items_data,
    validate_payment_data,
    validate_product_data,
    validate_store_data,
    validate_orders_data,
    validate_return_data
)

DATASETS = {
    "customers": {
        "file_path": "data/sample/customers.csv",
        "validator": validate_customer_data
    },

    "products": {
        "file_path": "data/sample/products.csv",
        "validator": validate_product_data
    },

    "stores": {
        "file_path": "data/sample/stores.csv",
        "validator": validate_store_data
    },

    "orders": {
        "file_path": "data/sample/orders.csv",
        "validator": validate_orders_data
    },

    "order_items": {
        "file_path": "data/sample/order_items.csv",
        "validator": validate_order_items_data
    },

    "payments": {
        "file_path": "data/sample/payments.csv",
        "validator": validate_payment_data
    },

    "returns": {
        "file_path": "data/sample/returns.csv",
        "validator": validate_return_data
    }
}