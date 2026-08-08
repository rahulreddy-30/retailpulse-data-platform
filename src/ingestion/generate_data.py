import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


# ============================================================
# CONFIGURATION
# ============================================================

NUM_CUSTOMERS = 10_000
NUM_PRODUCTS = 2_000
NUM_STORES = 100
NUM_ORDERS = 50_000
NUM_PAYMENTS = 50_000
NUM_RETURNS = 5_000

SEED = 42

# Project root:
# retailpulse-data-platform/
BASE_DIR = Path(__file__).resolve().parents[2]

# Output directory:
# retailpulse-data-platform/data/sample/
OUTPUT_DIR = BASE_DIR / "data" / "sample"

random.seed(SEED)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def random_date(start_date, end_date):
    """Generate a random date between two dates."""
    delta = end_date - start_date
    random_days = random.randint(0, delta.days)

    return start_date + timedelta(days=random_days)


def random_datetime(start_date, end_date):
    """Generate a random datetime between two dates."""
    delta = end_date - start_date
    random_seconds = random.randint(
        0,
        int(delta.total_seconds())
    )

    return start_date + timedelta(seconds=random_seconds)


# ============================================================
# CUSTOMER DATA
# ============================================================

def generate_customers():

    customers = []

    first_names = [
        "Rahul",
        "Amit",
        "Priya",
        "Sneha",
        "Arjun",
        "Vikram",
        "Ananya",
        "Kiran",
        "Neha",
        "Ravi"
    ]

    last_names = [
        "Reddy",
        "Sharma",
        "Patel",
        "Kumar",
        "Rao",
        "Singh",
        "Verma",
        "Mehta",
        "Gupta",
        "Nair"
    ]

    cities = [
        ("Hyderabad", "Telangana"),
        ("Bangalore", "Karnataka"),
        ("Chennai", "Tamil Nadu"),
        ("Mumbai", "Maharashtra"),
        ("Delhi", "Delhi"),
        ("Pune", "Maharashtra"),
        ("Kolkata", "West Bengal"),
        ("Vijayawada", "Andhra Pradesh"),
        ("Visakhapatnam", "Andhra Pradesh"),
        ("Kochi", "Kerala")
    ]

    start_date = datetime(2022, 1, 1)
    end_date = datetime(2025, 12, 31)

    for i in range(1, NUM_CUSTOMERS + 1):

        first_name = random.choice(first_names)
        last_name = random.choice(last_names)

        city, state = random.choice(cities)

        customers.append({
            "customer_id": f"CUST{i:06d}",
            "first_name": first_name,
            "last_name": last_name,
            "email": (
                f"{first_name.lower()}."
                f"{last_name.lower()}"
                f"{i}@example.com"
            ),
            "phone": f"9{random.randint(100000000, 999999999)}",
            "city": city,
            "state": state,
            "country": "India",
            "signup_date": random_date(
                start_date,
                end_date
            ).date(),
            "customer_segment": random.choice([
                "Bronze",
                "Silver",
                "Gold",
                "Platinum"
            ])
        })

    return pd.DataFrame(customers)


# ============================================================
# PRODUCT DATA
# ============================================================

def generate_products():

    products = []

    categories = {
        "Electronics": [
            "Mobile",
            "Laptop",
            "Tablet",
            "Headphones"
        ],
        "Fashion": [
            "Shirts",
            "Shoes",
            "Jeans",
            "Jackets"
        ],
        "Home": [
            "Furniture",
            "Kitchen",
            "Decor",
            "Lighting"
        ],
        "Beauty": [
            "Skincare",
            "Makeup",
            "Haircare",
            "Perfume"
        ],
        "Sports": [
            "Fitness",
            "Cricket",
            "Football",
            "Running"
        ]
    }

    brands = [
        "NovaTech",
        "UrbanStyle",
        "HomeCraft",
        "PureGlow",
        "SportMax"
    ]

    for i in range(1, NUM_PRODUCTS + 1):

        category = random.choice(
            list(categories.keys())
        )

        subcategory = random.choice(
            categories[category]
        )

        cost = round(
            random.uniform(100, 20_000),
            2
        )

        price = round(
            cost * random.uniform(1.15, 2.5),
            2
        )

        products.append({
            "product_id": f"PROD{i:06d}",
            "product_name": (
                f"{subcategory} Product {i}"
            ),
            "category": category,
            "subcategory": subcategory,
            "brand": random.choice(brands),
            "price": price,
            "cost": cost
        })

    return pd.DataFrame(products)


# ============================================================
# STORE DATA
# ============================================================

def generate_stores():

    stores = []

    locations = [
        ("Hyderabad", "Telangana", "South"),
        ("Bangalore", "Karnataka", "South"),
        ("Chennai", "Tamil Nadu", "South"),
        ("Mumbai", "Maharashtra", "West"),
        ("Pune", "Maharashtra", "West"),
        ("Delhi", "Delhi", "North"),
        ("Kolkata", "West Bengal", "East"),
        ("Kochi", "Kerala", "South"),
        ("Jaipur", "Rajasthan", "North"),
        ("Ahmedabad", "Gujarat", "West")
    ]

    for i in range(1, NUM_STORES + 1):

        city, state, region = random.choice(
            locations
        )

        stores.append({
            "store_id": f"STORE{i:04d}",
            "store_name": (
                f"RetailPulse Store {i}"
            ),
            "city": city,
            "state": state,
            "region": region
        })

    return pd.DataFrame(stores)


# ============================================================
# ORDER + ORDER ITEM DATA
# ============================================================

def generate_orders(
    customers,
    products,
    stores
):

    orders = []
    order_items = []

    order_statuses = [
        "COMPLETED",
        "COMPLETED",
        "COMPLETED",
        "SHIPPED",
        "CANCELLED",
        "PENDING"
    ]

    start_date = datetime(2024, 1, 1)
    end_date = datetime(2025, 12, 31)

    # --------------------------------------------------------
    # Convert IDs to Python lists once.
    # This avoids repeatedly using pandas.sample()
    # inside the 50,000-order loop.
    # --------------------------------------------------------

    customer_ids = customers[
        "customer_id"
    ].tolist()

    store_ids = stores[
        "store_id"
    ].tolist()

    # --------------------------------------------------------
    # Product lookup dictionary
    # --------------------------------------------------------

    product_lookup = (
        products
        .set_index("product_id")
        .to_dict("index")
    )

    product_ids = list(
        product_lookup.keys()
    )

    order_item_id = 1

    # --------------------------------------------------------
    # Generate orders
    # --------------------------------------------------------

    for i in range(
        1,
        NUM_ORDERS + 1
    ):

        order_id = f"ORD{i:07d}"

        customer_id = random.choice(
            customer_ids
        )

        store_id = random.choice(
            store_ids
        )

        order_date = random_datetime(
            start_date,
            end_date
        )

        # Each order contains 1–5 products
        number_of_products = random.randint(
            1,
            5
        )

        selected_product_ids = random.sample(
            product_ids,
            number_of_products
        )

        total_amount = 0

        # ----------------------------------------------------
        # Generate order items
        # ----------------------------------------------------

        for product_id in selected_product_ids:

            product = product_lookup[
                product_id
            ]

            quantity = random.randint(
                1,
                5
            )

            discount = round(
                random.uniform(
                    0,
                    0.25
                ),
                2
            )

            unit_price = product[
                "price"
            ]

            item_total = (
                unit_price
                * quantity
                * (1 - discount)
            )

            total_amount += item_total

            order_items.append({
                "order_item_id": (
                    f"ITEM{order_item_id:08d}"
                ),
                "order_id": order_id,
                "product_id": product_id,
                "quantity": quantity,
                "unit_price": unit_price,
                "discount": discount
            })

            order_item_id += 1

        # ----------------------------------------------------
        # Generate order
        # ----------------------------------------------------

        orders.append({
            "order_id": order_id,
            "customer_id": customer_id,
            "store_id": store_id,
            "order_date": order_date,
            "order_status": random.choice(
                order_statuses
            ),
            "total_amount": round(
                total_amount,
                2
            )
        })

    return (
        pd.DataFrame(orders),
        pd.DataFrame(order_items)
    )


# ============================================================
# PAYMENT DATA
# ============================================================

def generate_payments(orders):

    payments = []

    payment_methods = [
        "CREDIT_CARD",
        "DEBIT_CARD",
        "UPI",
        "NET_BANKING",
        "WALLET"
    ]

    for i, (_, order) in enumerate(
        orders.iterrows(),
        start=1
    ):

        payment_status = random.choices(
            [
                "SUCCESS",
                "FAILED",
                "PENDING"
            ],
            weights=[
                85,
                10,
                5
            ]
        )[0]

        payments.append({
            "payment_id": f"PAY{i:07d}",
            "order_id": order[
                "order_id"
            ],
            "payment_date": order[
                "order_date"
            ],
            "payment_method": random.choice(
                payment_methods
            ),
            "payment_status": payment_status,
            "amount": order[
                "total_amount"
            ]
        })

    return pd.DataFrame(payments)


# ============================================================
# RETURN DATA
# ============================================================

def generate_returns(
    orders,
    order_items
):

    returns = []

    return_reasons = [
        "DAMAGED",
        "WRONG_ITEM",
        "NOT_SATISFIED",
        "SIZE_ISSUE",
        "OTHER"
    ]

    number_of_returns = min(
        NUM_RETURNS,
        len(order_items)
    )

    eligible_items = order_items.sample(
        number_of_returns,
        random_state=SEED
    )

    # --------------------------------------------------------
    # Create order lookup dictionary
    # Avoid searching the orders DataFrame for every return.
    # --------------------------------------------------------

    order_lookup = (
        orders
        .set_index("order_id")
        .to_dict("index")
    )

    for i, (_, item) in enumerate(
        eligible_items.iterrows(),
        start=1
    ):

        order = order_lookup[
            item["order_id"]
        ]

        return_date = (
            order["order_date"]
            + timedelta(
                days=random.randint(
                    1,
                    30
                )
            )
        )

        refund_amount = round(
            item["unit_price"]
            * item["quantity"]
            * (1 - item["discount"]),
            2
        )

        returns.append({
            "return_id": f"RET{i:07d}",
            "order_id": item[
                "order_id"
            ],
            "product_id": item[
                "product_id"
            ],
            "return_date": return_date,
            "return_reason": random.choice(
                return_reasons
            ),
            "refund_amount": refund_amount
        })

    return pd.DataFrame(returns)


# ============================================================
# SAVE DATA
# ============================================================

def save_data(dataframes):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    for filename, dataframe in dataframes.items():

        filepath = (
            OUTPUT_DIR
            / f"{filename}.csv"
        )

        print(
            f"Writing {filename}.csv "
            f"({len(dataframe):,} records)..."
        )

        dataframe.to_csv(
            filepath,
            index=False
        )

        print(
            f"Completed {filename}.csv"
        )


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 60)
    print("RetailPulse Data Generator")
    print("=" * 60)

    print("\nGenerating customers...")
    customers = generate_customers()

    print("Generating products...")
    products = generate_products()

    print("Generating stores...")
    stores = generate_stores()

    print("Generating orders and order items...")
    orders, order_items = generate_orders(
        customers,
        products,
        stores
    )

    print("Generating payments...")
    payments = generate_payments(
        orders
    )

    print("Generating returns...")
    returns = generate_returns(
        orders,
        order_items
    )

    dataframes = {
        "customers": customers,
        "products": products,
        "stores": stores,
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
        "returns": returns
    }

    print("\nSaving datasets...")

    save_data(
        dataframes
    )

    print("\n" + "=" * 60)
    print("Data generation completed successfully!")
    print("=" * 60)

    print("\nDataset summary:")

    for name, dataframe in dataframes.items():
        print(
            f"{name:<15} "
            f"{len(dataframe):>10,} records"
        )


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()