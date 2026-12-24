
from src.ingestion.load_data import load_csv
from src.transformation.clean_data import (
    remove_duplicates,
    standardize_team_names,
    standardize_match_dates,
    save_as_parquet
)    

matches = load_csv("data/matches.csv")
deliveries = load_csv("data/deliveries.csv")

clean_matches = remove_duplicates(matches, "Matches")
clean_deliveries = remove_duplicates(deliveries, "Deliveries")

print("\nTRANSFORMATION SUMMARY")
print("-" * 35)

print("Matches:", matches.height, "->", clean_matches.height)
print("Deliveries:", deliveries.height, "->", clean_deliveries.height)

clean_matches = standardize_team_names(
    clean_matches,
    ["team1", "team2", "toss_winner", "winner"]
)

clean_deliveries = standardize_team_names(
    clean_deliveries,
    ["batting_team", "bowling_team"]
)

clean_matches = standardize_match_dates(clean_matches)

print("\nTRANSFORMATION CHECK")
print("Date type:", clean_matches.schema["date"])
print("Unique teams:", clean_matches["team1"].n_unique())

save_as_parquet(clean_matches, "data/processed/matches.parquet")
save_as_parquet(clean_deliveries, "data/processed/deliveries.parquet")

print("\nPARQUET FILES CREATED")