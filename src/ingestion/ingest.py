from pathlib import Path
import pandas as pd
import logging
from config.datasets import DATASETS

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


def validate_input_file(file_path):

    # Check if file exists
    if not file_path.exists():

        logger.warning('Input file doesnot exist')

        return False

    # Check if file is empty
    if file_path.stat().st_size == 0 :

        logger.warning('Input file is empty')

        return False
    path_obj = Path(file_path)
    logger.info(f"Input file validation passed for {path_obj.stem}")

    return True

def ingest_file(file_path, validator):
    if not validate_input_file(file_path):
        return
    try:
        df = pd.read_csv(file_path)
        
    except Exception as e:
        logger.error(f"Failed to read the file{e}")
        return

    result = validator(df)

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

def main():

    for dataset_name, config in DATASETS.items():

        file_path = Path(config["file_path"])

        validator = config["validator"]

        logger.info(
            f"Starting ingestion for {dataset_name}"
        )

        ingest_file(
            file_path,
            validator
        )

if __name__ == '__main__':
    main()