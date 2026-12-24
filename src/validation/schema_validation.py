
import logging
import polars as pl

logger = logging.getLogger(__name__)


def validate_columns(df, required_columns):
    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        logger.error("Missing required columns: %s", missing_columns)
        raise ValueError(f"Missing required columns: {missing_columns}")

    logger.info("Schema validation successful")
    return True


def validate_data_types(df, expected_schema):
    mismatches = {}

    for column, expected_type in expected_schema.items():
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

        actual_type = df.schema[column]

        if actual_type != expected_type:
            mismatches[column] = {
                "expected": expected_type,
                "actual": actual_type
            }

    if mismatches:
        logger.error("Data type mismatches: %s", mismatches)
        raise TypeError(f"Data type mismatches: {mismatches}")

    logger.info("Data type validation successful")
    return True


def check_nulls(df, critical_columns):
    null_counts = {}

    for column in critical_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

        count = df[column].null_count()

        if count > 0:
            null_counts[column] = count

    if null_counts:
        logger.error("Null values found: %s", null_counts)
        return False

    logger.info("Null validation successful")
    return True


def check_duplicates(df):
    original_count = df.height
    unique_count = df.unique().height

    duplicate_count = original_count - unique_count

    if duplicate_count > 0:
        logger.warning(
            "Found %s duplicate records",
            duplicate_count
        )
    else:
        logger.info("No duplicate records found")

    return duplicate_count


def validate_run_totals(df):
    invalid_rows = df.filter(
        pl.col("total_runs") != (
            pl.col("batsman_runs") + pl.col("extra_runs")
        )
    )

    invalid_count = invalid_rows.height

    if invalid_count > 0:
        logger.error("Found %s invalid run-total records", invalid_count)
        return False

    logger.info("Run-total validation successful")
    return True

def validate_extra_runs(df):
    calculated_extras = (
        pl.col("wide_runs")
        + pl.col("bye_runs")
        + pl.col("legbye_runs")
        + pl.col("noball_runs")
        + pl.col("penalty_runs")
    )

    invalid_rows = df.filter(
        pl.col("extra_runs") != calculated_extras
    )

    invalid_count = invalid_rows.height

    if invalid_count > 0:
        logger.error("Found %s invalid extra-run records", invalid_count)
        return False

    logger.info("Extra-run validation successful")
    return True    


def validate_match_references(matches, deliveries):
    valid_match_ids = matches.select("id")

    invalid_deliveries = deliveries.join(
        valid_match_ids,
        left_on="match_id",
        right_on="id",
        how="anti"
    )

    invalid_count = invalid_deliveries.height

    if invalid_count > 0:
        logger.error(
            "Found %s deliveries referencing unknown matches",
            invalid_count
        )
        return False

    logger.info("Match reference validation successful")
    return True