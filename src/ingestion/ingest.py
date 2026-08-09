from pathlib import Path
import pandas as pd
import logging
from src.validation.validators import validate_customer_data

PROCESSED_DIR = Path("data/processed")
ERROR_DIR = Path("data/error")

PROCESSED_DIR.mkdir(
    parents=True,
    exist_ok=True
)

ERROR_DIR.mkdir(
    parents=True,
    exist_ok=True
)

logging.basicConfig(level=logging.INFO, format= "%(asctime)s | %(levelname)s | %(message)s")

logger = logging.getLogger(__name__)

logger.info('Retail Pulse ingestion pipeline started')

file_path = Path("data/sample/customers.csv")

def validate_input_file(file_path):

    # Check if file exists
    if not file_path.exists():

        logger.warning('Input file doesnot exist')

        return False

    # Check if file is empty
    if file_path.stat().st_size == 0 :

        logger.warning('Input file is empty')

        return False

    logger.info("Input file validation passed")

    return True

def main():
    if not validate_input_file(file_path):
        return
    try:
        df = pd.read_csv(file_path)
        
    except Exception as e:
        logger.error(f"Failed to read the file{e}")
        return

    result = validate_customer_data(df)

    if result:
        output_path = PROCESSED_DIR / file_path.name
        df.to_csv(
                output_path,
                index=False
            )
        logger.info(
            f"Data successfully written to {output_path}")
    else:
        output_path = ERROR_DIR / file_path.name
        df.to_csv(
                output_path,
                index=False
            )
        logger.error(
    f"Data validation failed. "
    f"Data written to {output_path}"
)

if __name__ == '__main__':
    main()