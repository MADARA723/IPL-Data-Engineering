
from src.ingestion.pipeline import run_ingestion

matches, deliveries, results = run_ingestion()

print("\nIPL INGESTION SUMMARY")
print("=" * 40)

print(f"Matches loaded: {matches.height}")
print(f"Deliveries loaded: {deliveries.height}")

print("\nVALIDATION REPORT")
print("=" * 40)

for check, details in results.items():
    print(f"{check}: {details['status']}")

import polars as pl

matches_parquet = pl.read_parquet(
    "data/processed/matches.parquet"
)

deliveries_parquet = pl.read_parquet(
    "data/processed/deliveries.parquet"
)

assert matches_parquet.height == 756
assert deliveries_parquet.height == 179055

print("\nPARQUET VERIFICATION")
print("=" * 40)
print("Matches Parquet:", matches_parquet.shape)
print("Deliveries Parquet:", deliveries_parquet.shape)
print("Parquet verification: PASS")