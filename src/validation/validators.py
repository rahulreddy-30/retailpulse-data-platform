import pandas as pd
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

        print("Schema validation failed")

        print("Missing columns:", missing_columns)

        print("Extra columns:", extra_columns)

        return False

    # 5. If everything is correct
    print("Schema validation passed")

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
            print(
                f"Required field validation failed: "
                f"{column} contains null values"
            )
            return False
    print("Required fields validation passed")
    return True

UNIQUE_CUSTOMER_COLUMNS = [
    "customer_id",
    "email"
]

def validate_unique_fields(df):
    for column in UNIQUE_CUSTOMER_COLUMNS:
        customer_data = df[column]
        if customer_data.duplicated().sum()>0:
             print(
                            f"Unique validation failed: "
                            f"{column} contains duplicate values"
                        )
             return False
    print("Unique fields validation passed")
    return True

def validate_data_types(df):
    df["signup_date"] = pd.to_datetime(
        df["signup_date"],
        errors="coerce"
)
    if df["signup_date"].isna().sum() > 0:
        print("Data types validation failed: Invalid date format in signup_date")
        return False
    print('data types check passed')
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
        print("Business rules validation failed: Invalid customer_segment values found")
        print(invalid_segments)
        return False
    print('business rules logic passed')
    return True

def validate_dates(df):

    df["signup_date"] = pd.to_datetime(
        df["signup_date"],
        errors="coerce"
    )

    invalid_dates = df[
        df["signup_date"] > pd.Timestamp.today()
    ]

    if not invalid_dates.empty:

        print(
            "Date validation failed: "
            "signup_date contains future dates"
        )

        return False

    print("Date validation passed")

    return True

def validate_customer_data(df):
    schema_valid = validate_schema(df)
    required_valid = validate_required_columns(df)
    unique_valid = validate_unique_fields(df)
    datatype_valid = validate_data_types(df)
    business_valid = validate_business_rules(df)
    date_valid = validate_dates(df)

    if schema_valid == False \
   or required_valid == False \
   or unique_valid == False \
   or datatype_valid == False \
   or business_valid == False \
   or date_valid == False:

        return False

    return True
