
import logging
import polars as pl

logger = logging.getLogger(__name__)


def remove_duplicates(df: pl.DataFrame, dataset_name: str):
    original_count = df.height

    cleaned_df = df.unique(maintain_order=True)

    removed_count = original_count - cleaned_df.height

    logger.info(
        "%s | Original: %s | Cleaned: %s | Removed: %s",
        dataset_name,
        original_count,
        cleaned_df.height,
        removed_count
    )

    return cleaned_df


def standardize_team_names(df: pl.DataFrame, columns: list[str]):
    team_mapping = {
        "Delhi Daredevils": "Delhi Capitals",
        "Kings XI Punjab": "Punjab Kings",
        "Rising Pune Supergiant": "Rising Pune Supergiants"
    }

    for column in columns:
        if column in df.columns:
            df = df.with_columns(
                pl.col(column)
                .replace(team_mapping)
            )

    return df


def standardize_match_dates(df: pl.DataFrame):
    return df.with_columns(
        pl.col("date")
        .str.to_date(format="%Y-%m-%d", strict=False)
        .alias("date")
    )


from pathlib import Path

def save_as_parquet(df: pl.DataFrame, output_path: str):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    df.write_parquet(path, compression="zstd")

    logger.info(
        "Saved Parquet: %s | Rows: %s | Size: %.2f MB",
        path,
        df.height,
        path.stat().st_size / (1024 * 1024)
    )