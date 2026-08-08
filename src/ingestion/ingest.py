from pathlib import Path
import pandas as pd


file_path = Path("data/sample/customers.csv")

df = pd.read_csv(file_path)

from src.validation.validators import validate_customer_data

df = pd.read_csv(file_path)

result = validate_customer_data(df)

print(result)