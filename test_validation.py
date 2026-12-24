import polars as pl
from src.ingestion.load_data import load_csv
from src.validation.schema_validation import (
    validate_columns,
    validate_data_types,
    check_nulls,
    check_duplicates,
    validate_run_totals,
    validate_extra_runs,
    validate_match_references

)

matches = load_csv("data/matches.csv")

deliveries = load_csv("data/deliveries.csv")

required_columns = [
    "id",
    "Season",
    "city",
    "date",
    "team1",
    "team2",
    "winner"
]

expected_schema = {
    "id": pl.Int64,
    "Season": pl.String,
    "city": pl.String,
    "date": pl.String,
    "team1": pl.String,
    "team2": pl.String,
    "winner": pl.String
}

column_result = validate_columns(matches, required_columns)
type_result = validate_data_types(matches, expected_schema)

print("Column validation:", column_result)
print("Type validation:", type_result)

critical_columns = ["id", "Season", "team1", "team2"]

null_result = check_nulls(matches, critical_columns)

print("Null validation:", null_result)

matches_duplicates = check_duplicates(matches)
deliveries_duplicates = check_duplicates(deliveries)

print("Matches duplicate records:", matches_duplicates)
print("Deliveries duplicate records:", deliveries_duplicates)

run_result = validate_run_totals(deliveries)
print("Run-total validation:", run_result)

extra_result = validate_extra_runs(deliveries)
print("Extra-run validation:", extra_result)

reference_result = validate_match_references(matches, deliveries)
print("Referential integrity:", reference_result)