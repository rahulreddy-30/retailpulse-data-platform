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
