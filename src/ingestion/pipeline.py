
import logging

from src.ingestion.load_data import load_csv
from src.validation.validation_pipeline import run_validation
from src.transformation.clean_data import (
    remove_duplicates,
    standardize_team_names,
    standardize_match_dates,
    save_as_parquet
)

logger = logging.getLogger(__name__)


def run_ingestion():
    logger.info("Starting IPL data pipeline")

    matches = load_csv("data/matches.csv")
    deliveries = load_csv("data/deliveries.csv")

    # Validate raw data
    validation_results = run_validation(matches, deliveries)

    # Stop transformation if any validation fails
    failed_checks = [
        name for name, details in validation_results.items()
        if details["status"] == "FAIL"
    ]

    if failed_checks:
        raise ValueError(f"Data validation failed: {failed_checks}")

    # Transform data
    clean_matches = remove_duplicates(matches, "Matches")
    clean_deliveries = remove_duplicates(deliveries, "Deliveries")

    clean_matches = standardize_team_names(
        clean_matches,
        ["team1", "team2", "toss_winner", "winner"]
    )

    clean_deliveries = standardize_team_names(
        clean_deliveries,
        ["batting_team", "bowling_team"]
    )

    clean_matches = standardize_match_dates(clean_matches)

    # Save processed data
    save_as_parquet(
        clean_matches,
        "data/processed/matches.parquet"
    )

    save_as_parquet(
        clean_deliveries,
        "data/processed/deliveries.parquet"
    )

    logger.info("IPL data pipeline completed successfully")

    return clean_matches, clean_deliveries, validation_results
