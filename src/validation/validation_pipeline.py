 
import logging

from src.validation.schema_validation import (
    validate_columns,
    validate_data_types,
    check_nulls,
    check_duplicates,
    validate_run_totals,
    validate_extra_runs,
    validate_match_references
)

logger = logging.getLogger(__name__)


def run_validation(matches, deliveries):
    results = {}

    checks = {
        "matches_columns": lambda: validate_columns(
            matches,
            ["id", "Season", "team1", "team2", "venue"]
        ),

        "matches_nulls": lambda: check_nulls(
            matches,
            ["id", "Season", "team1", "team2"]
        ),

        "deliveries_columns": lambda: validate_columns(
            deliveries,
            ["match_id", "inning", "over", "ball",
             "batsman_runs", "extra_runs", "total_runs"]
        ),

        "deliveries_duplicates": lambda: check_duplicates(deliveries),

        "run_totals": lambda: validate_run_totals(deliveries),

        "extra_runs": lambda: validate_extra_runs(deliveries),

        "match_references": lambda: validate_match_references(
            matches, deliveries
        )
    }

    for check_name, check_function in checks.items():
        try:
            result = check_function()

            if check_name == "deliveries_duplicates":
               status = "WARNING" if result > 0 else "PASS"
            else:
               status = "PASS" if result is True else "FAIL"

            results[check_name] = {
               "status": status,
               "result": result
        }

        except Exception as error:
            logger.exception("Validation failed: %s", check_name)

            results[check_name] = {
                "status": "FAIL",
                "error": str(error)
            }

    return results
