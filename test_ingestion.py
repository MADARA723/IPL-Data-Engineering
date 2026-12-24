
from src.ingestion.load_data import load_csv

# Load IPL datasets
matches = load_csv("data/matches.csv")
deliveries = load_csv("data/deliveries.csv")

# Display ingestion summary
print("IPL Dataset Ingestion Summary")
print("-" * 35)

print(f"Matches records: {matches.height}")
print(f"Matches columns: {matches.width}")

print(f"Deliveries records: {deliveries.height}")
print(f"Deliveries columns: {deliveries.width}")
