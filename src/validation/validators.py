import pandas as pd
import logging

logger = logging.getLogger(__name__)
EXPECTED_CUSTOMER_COLUMNS = [
    'customer_id',
    'first_name',
    'last_name',
    'email',
    'phone',
    'city',
    'state',
    'country',
    'signup_date',
    'customer_segment'
]


def validate_schema(df):

    # 1. Get the actual columns from the DataFrame
    actual_columns = df.columns.tolist()

    # 2. Find columns that are expected but missing
    missing_columns = set(EXPECTED_CUSTOMER_COLUMNS) - set(actual_columns)

    # 3. Find columns that exist but shouldn't
    extra_columns = set(actual_columns) - set(EXPECTED_CUSTOMER_COLUMNS)

    # 4. If there are missing or extra columns,
    #    print the problem and return False
    if missing_columns or extra_columns:
        return False
    return True

REQUIRED_CUSTOMER_COLUMNS = [
    "customer_id",
    "email",
    "signup_date"
]

def validate_required_columns(df):
    for column in REQUIRED_CUSTOMER_COLUMNS:
        column_data = df[column]
        if column_data.isna().sum() > 0:
            return False
    return True

UNIQUE_CUSTOMER_COLUMNS = [
    "customer_id",
    "email"
]

def validate_unique_fields(df):
    for column in UNIQUE_CUSTOMER_COLUMNS:
        customer_data = df[column]
        if customer_data.duplicated().sum()>0:
            return False
    return True

def validate_data_types(df):
    df["signup_date"] = pd.to_datetime(
        df["signup_date"],
        errors="coerce"
)
    if df["signup_date"].isna().sum() > 0:
        return False
    return True

VALID_CUSTOMER_SEGMENTS = {
    "Bronze",
    "Silver",
    "Gold",
    "Platinum"
}

def validate_business_rules(df):
    invalid_segments = df[~df["customer_segment"].isin(VALID_CUSTOMER_SEGMENTS)]
    if not invalid_segments.empty:
        return False
    return True

def validate_dates(df):
    invalid_dates = df[
        df["signup_date"] > pd.Timestamp.today()
    ]

    if not invalid_dates.empty:
        return False
    return True

def validate_customer_data(df):
    schema_valid = validate_schema(df)
    required_valid = validate_required_columns(df)
    unique_valid = validate_unique_fields(df)
    datatype_valid = validate_data_types(df)
    business_valid = validate_business_rules(df)
    date_valid = validate_dates(df)

    if schema_valid:
        logger.info('Schema validation passed')
    else:
        logger.error('Schema validation failed')

    if required_valid:
        logger.info('Required fields validation passed')
    else:
        logger.error('Required fields validation failed')

    if unique_valid:
        logger.info('Unique fields validation passed')
    else:
        logger.error('Unique fields validation failed')

    if datatype_valid:
        logger.info('Date validation passed')
    else:
        logger.error('Date validation failed')

    if business_valid:
        logger.info('Business rules validation passed')
    else:
        logger.error('Business rules validation failed')

    if date_valid:
        logger.info('Date validation passed')
    else:
        logger.error('Date validation passed')

    if  schema_valid == False \
   or required_valid == False \
    or unique_valid == False \
   or datatype_valid == False \
   or business_valid == False \
   or date_valid == False:

        return False

    return True

EXPECTED_PRODUCT_COLUMNS = [
    'product_id',
    'product_name',
    'category',
    'subcategory',
    'brand',
    'price',
    'cost'
]


def validate_product_data(df):
    actual_columns = df.columns.tolist()
    missing_columns = set(EXPECTED_PRODUCT_COLUMNS) - set(actual_columns)
    extra_columns = set(actual_columns) - set(EXPECTED_PRODUCT_COLUMNS)

    if missing_columns or extra_columns:
        return False
    return True


EXPECTED_STORE_COLUMNS = [
    'store_id',
    'store_name',
    'city',
    'state',
    'region'
]

def validate_store_schema(df):
    actual_columns = df.columns.tolist()
    missing_columns = set(EXPECTED_STORE_COLUMNS) - set(actual_columns)
    extra_columns = set(actual_columns) - set(EXPECTED_STORE_COLUMNS)

    if missing_columns or extra_columns:
        return False
    return True

def validate_store_required_fields(df):
    required_columns = ['store_id', 'store_name', 'city', 'state', 'region']
    for column in required_columns:
        if column not in df.columns or df[column].isnull().any():
            return False
    return True

UNIQUE_STORE_COLUMNS = ['store_id']
def validate_store_unique_fields(df):
    for column in UNIQUE_STORE_COLUMNS:
        store_data = df[column]
        if store_data.duplicated().sum()>0:
            return False
    return True

def validate_store_data(df):
    schema_validation = validate_store_schema(df)
    required_fields_validation = validate_store_required_fields(df)
    unique_fields_validation = validate_store_unique_fields(df)

    logger.info('Store validation has started')

    if schema_validation:
        logger.info('Store Schema validation has passed')
    else:
        logger.error('Store Schema validation has failed')

    if required_fields_validation:
        logger.info('Required fields validation has passed')
    else:
        logger.error('Required fields validation has failed')

    if unique_fields_validation:
        logger.info('Unique fields validation has passed')
    else:
        logger.error('Unique fields validation has failed')

    if schema_validation == False \
        or schema_validation == False \
        or unique_fields_validation == False:
        return False
    
    return True

EXPECTED_ORDER_COLUMNS = [
    'order_id',
    'store_id',
    'customer_id',
    'order_date',
    'order_status',
    'total_amount'
]

def validate_order_schema(df):
    actual_columns = df.columns.tolist()
    missing_columns = set(EXPECTED_ORDER_COLUMNS) - set(actual_columns)
    extra_columns = set(actual_columns) -  set(EXPECTED_ORDER_COLUMNS)

    if missing_columns or extra_columns:
        return False
    return True

REQUIRED_ORDER_COLUMNS = [
    'order_id',
    'store_id',
    'customer_id',
    'order_date',
    'order_status',
    'total_amount'
]

def required_order_columns(df):
    for column in REQUIRED_ORDER_COLUMNS:
        column_data = df[column]
        if column_data.isna().sum() > 0:
            return False
    return True

UNIQUE_ORDER_COLUMNS = ['order_id']

def unique_order_columns(df):
    for column in UNIQUE_ORDER_COLUMNS:
        column_data = df[column]
        if column_data.duplicated().sum()>0:
            return False
    return True

ORDER_STATUS = [
    'COMPLETED',
    'PENDING',
    'CANCELLED',
    'SHIPPED'
]

def validate_order_status(df):
    invalid_values = df[~df['order_status'].isin(ORDER_STATUS)]
    if not invalid_values.empty:
        return False
    return True

def validate_order_date(df):
    df["order_date"] = pd.to_datetime(
            df["order_date"],
            errors="coerce"
    )
    if df["order_date"].isna().sum() > 0:
        return False

    invalid_dates = df[
            df["order_date"] > pd.Timestamp.today()
        ]
    if not invalid_dates.empty:
        return False
    return True

def validate_order_amount(df):
    amount = (df['total_amount']>0).all()
    if not amount:
        return False
    return True

def validate_orders_data(df):
    orders_schema = validate_order_schema(df)
    orders_required_cols = required_order_columns(df)
    orders_unique_cols = unique_order_columns(df)
    orders_date_valid = validate_order_date(df)
    order_status = validate_order_status(df)
    order_amount = validate_order_amount(df)

    if orders_schema:
        logger.info('Orders Schema validation passed')
    else:
        logger.error('Orders Schema validation failed')
    
    if orders_required_cols:
        logger.info('Orders Required fields validation passed')
    else:
        logger.error('Orders Required fields validation failed')
    
    if orders_unique_cols:
        logger.info('Orders Unique fields validation passed')
    else:
        logger.error('Orders Unique fields validation failed')
    
    if orders_date_valid:
        logger.info('Orders Date validation passed')
    else:
        logger.error('Orders Date validation failed')
    
    if order_status:
        logger.info('Order Status validation passed')
    else:
        logger.error('Order Status validation failed')
    
    if order_amount:
        logger.info('Order Amount validation passed')
    else:
        logger.error('Order Amount validation failed')
    
    if  orders_schema == False \
       or orders_required_cols == False \
        or orders_unique_cols == False \
       or orders_date_valid == False \
       or order_status == False \
       or order_amount == False:
    
        return False
    
    return True


EXPECTED_ORDER_ITEMS_COLUMNS = [
    'order_item_id',
    'order_id',
    'product_id',
    'quantity',
    'unit_price',
    'discount'
]

def order_items_schema(df):
    actual_columns = df.columns.tolist()
    missing_columns = set(EXPECTED_ORDER_ITEMS_COLUMNS) - set(actual_columns)
    extra_columns = set(actual_columns) - set(EXPECTED_ORDER_ITEMS_COLUMNS)

    if missing_columns or extra_columns:
        return False
    return True

REQUIRED_ORDER_ITEMS_COLUMNS = [
    'order_item_id',
    'order_id',
    'product_id',
    'quantity',
    'unit_price',
    'discount'
]

def required_order_items_columns(df):
    for column in REQUIRED_ORDER_ITEMS_COLUMNS:
        column_data = df[column]
        if column_data.isna().sum() > 0:
            return False
    return True

UNIQUE_ORDER_ITEMS_COLUMNS =[
    'order_item_id'
]

def unique_order_items_columns(df):
    for column in UNIQUE_ORDER_ITEMS_COLUMNS:
        column_data = df[column]
        if column_data.duplicated().sum()>0:
            return False
    return True

def business_rules_order_items(df):
    if (df['quantity'] <= 0).any():
        return False
    if (df['unit_price'] <= 0).any():
        return False
    if (df['discount'] < 0).any():
        return False
    if not df['discount'].between(0, 1).all():
        return False
    return True

def validate_order_items_data(df):
    schema_valid = order_items_schema(df)
    required_valid = required_order_items_columns(df)
    unique_valid = unique_order_items_columns(df)
    business_valid = business_rules_order_items(df)

    if schema_valid:
        logger.info('Order Items Schema validation passed')
    else:
        logger.error('Order Items Schema validation failed')

    if required_valid:
        logger.info('Order Items Required fields validation passed')
    else:
        logger.error('Order Items Required fields validation failed')

    if unique_valid:
        logger.info('Order Items Unique fields validation passed')
    else:
        logger.error('Order Items Unique fields validation failed')

    if business_valid:
        logger.info('Order Items Business rules validation passed')
    else:
        logger.error('Order Items Business rules validation failed')

    if  schema_valid == False \
       or required_valid == False \
       or unique_valid == False \
         or business_valid == False:
          return False
    return True

#['WALLET' 'CREDIT_CARD' 'NET_BANKING' 'DEBIT_CARD' 'UPI']
#['SUCCESS' 'FAILED' 'PENDING']

EXPECTED_PAYMENT_COLUMNS = [
    'payment_id',
    'order_id',
    'payment_date',
    'payment_method',
    'payment_status',
    'amount'
]

def validate_payment_schema(df):
    actual_columns = df.columns.tolist()
    missing_columns = set(EXPECTED_PAYMENT_COLUMNS) - set(actual_columns)
    extra_columns = set(actual_columns) - set(EXPECTED_PAYMENT_COLUMNS)

    if missing_columns or extra_columns:
        return False
    return True

REQUIRED_PAYMENT_COLUMNS = [
    'payment_id',
    'order_id',
    'payment_date',
    'payment_method',
    'payment_status',
    'amount'
]

def validate_payment_required_fields(df):
    for column in REQUIRED_PAYMENT_COLUMNS:
        column_data = df[column]
        if column_data.isna().sum() > 0:
            return False
    return True

UNIQUE_PAYMENT_COLUMNS = [
    'payment_id'
]

def validate_payment_unique_fields(df):
    for column in UNIQUE_PAYMENT_COLUMNS:
        column_data = df[column]
        if column_data.duplicated().sum()>0:
            return False
    return True

valid_payment_methods = ['WALLET', 'CREDIT_CARD', 'NET_BANKING', 'DEBIT_CARD', 'UPI']
valid_payment_statuses = ['SUCCESS', 'FAILED', 'PENDING']

def validate_payment_business_rules(df):
    if (df['amount'] <= 0).any():
        return False
    if not df['payment_method'].isin(valid_payment_methods).all():
        return False
    if not df['payment_status'].isin(valid_payment_statuses).all():
        return False
    return True

def validate_payment_dates(df):
    df["payment_date"] = pd.to_datetime(
            df["payment_date"],
            errors="coerce"
    )
    if df["payment_date"].isna().sum() > 0:
        return False

    invalid_dates = df[
            df["payment_date"] > pd.Timestamp.today()
        ]
    if not invalid_dates.empty:
        return False
    return True


def validate_payment_data(df):
    schema_valid = validate_payment_schema(df)
    required_valid = validate_payment_required_fields(df)
    unique_valid = validate_payment_unique_fields(df)
    business_valid = validate_payment_business_rules(df)
    date_valid = validate_payment_dates(df)

    if schema_valid:
        logger.info('Payment Schema validation passed')
    else:
        logger.error('Payment Schema validation failed')

    if required_valid:
        logger.info('Payment Required fields validation passed')
    else:
        logger.error('Payment Required fields validation failed')

    if unique_valid:
        logger.info('Payment Unique fields validation passed')
    else:
        logger.error('Payment Unique fields validation failed')

    if business_valid:
        logger.info('Payment Business rules validation passed')
    else:
        logger.error('Payment Business rules validation failed')

    if date_valid:
        logger.info('Payment Date validation passed')
    else:
        logger.error('Payment Date validation failed')

    if  schema_valid == False \
       or required_valid == False \
       or unique_valid == False \
        or business_valid == False \
        or date_valid == False:
            return False
    return True


EXPECTED_RETURN_COLUMNS = [
    "return_id",
    "order_id",
    "product_id",
    "return_date",
    "return_reason",
    "refund_amount"
]

def validate_return_schema(df):
    actual_columns = df.columns.tolist()
    missing_columns = set(EXPECTED_RETURN_COLUMNS) - set(actual_columns)
    extra_columns = set(actual_columns) - set(EXPECTED_RETURN_COLUMNS)

    if missing_columns or extra_columns:
        return False
    return True

REQUIRED_RETURN_COLUMNS = [
    "return_id",
    "order_id",
    "product_id",
    "return_date",
    "return_reason",
    "refund_amount"
]

def validate_return_required_fields(df):
    for column in REQUIRED_RETURN_COLUMNS:
        column_data = df[column]
        if column_data.isna().sum() > 0:
            return False
    return True

UNIQUE_RETURN_COLUMNS = [
    "return_id"
]

def validate_return_unique_fields(df):
    for column in UNIQUE_RETURN_COLUMNS:
        column_data = df[column]
        if column_data.duplicated().sum() > 0:
            return False
    return True

valid_return_reasons = ['DAMAGED', 'OTHER', 'WRONG_ITEM', 'NOT_SATISFIED', 'SIZE_ISSUE']

def validate_return_business_rules(df):
    if (df['refund_amount'] <= 0).any():
        return False
    if not df['return_reason'].isin(valid_return_reasons).all():
        return False
    return True

def validate_return_dates(df):
    df["return_date"] = pd.to_datetime(
            df["return_date"],
            errors="coerce"
    )
    if df["return_date"].isna().sum() > 0:
        return False
    if df['return_date'].max() > pd.Timestamp.today():
        return False    
    return True



def validate_return_data(df):
    schema_valid = validate_return_schema(df)
    required_valid = validate_return_required_fields(df)
    unique_valid = validate_return_unique_fields(df)
    business_valid = validate_return_business_rules(df)
    dates_valid = validate_return_dates(df)

    if schema_valid:
        logger.info('Return Schema validation passed')
    else:
        logger.error('Return Schema validation failed')

    if required_valid:
        logger.info('Return Required fields validation passed')
    else:
        logger.error('Return Required fields validation failed')

    if unique_valid:
        logger.info('Return Unique fields validation passed')
    else:
        logger.error('Return Unique fields validation failed')

    if business_valid:
        logger.info('Return Business rules validation passed')
    else:
        logger.error('Return Business rules validation failed')

    if dates_valid:
        logger.info('Return Dates validation passed')
    else:
        logger.error('Return Dates validation failed')
    

    if  schema_valid == False \
       or required_valid == False \
       or unique_valid == False \
        or business_valid == False \
        or dates_valid == False:
            return False
    return True


