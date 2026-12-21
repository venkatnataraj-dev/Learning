import csv
from pathlib import Path

# customers.csv is in the same folder as this file
csv_file = Path(__file__).with_name("customers.csv")

with open(csv_file, encoding="utf-8-sig", newline="") as file:
    for row in csv.DictReader(file):
        print(row["customer_id"], row["name"], row["email"], row["age"])
