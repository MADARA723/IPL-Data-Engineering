
from src.ingestion.load_data import load_csv
from src.validation.validation_pipeline import run_validation

matches = load_csv("data/matches.csv")
deliveries = load_csv("data/deliveries.csv")

results = run_validation(matches, deliveries)

print("\nIPL DATA QUALITY REPORT")
print("=" * 45)

for check, details in results.items():
    print(f"{check}: {details['status']}")

    if "result" in details:
        print(f"  Result: {details['result']}")

    if "error" in details:
        print(f"  Error: {details['error']}")
