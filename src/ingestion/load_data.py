
from pathlib import Path
import logging
import polars as pl

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def load_csv(file_path: str) -> pl.DataFrame:
    path = Path(file_path)

    if not path.exists():
        logger.error("File not found: %s", path)
        raise FileNotFoundError(f"File not found: {path}")

    try:
        logger.info("Starting ingestion: %s", path)

        df = pl.read_csv(path)

        logger.info(
            "Successfully loaded %s | Rows: %s | Columns: %s",
            path.name,
            df.height,
            df.width
        )

        return df

    except Exception as error:
        logger.exception("Failed to load CSV: %s", path)
        raise RuntimeError(
            f"Failed to load CSV: {error}"
        ) from error
