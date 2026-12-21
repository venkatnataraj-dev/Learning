import csv
import json
import logging
from pathlib import Path

folder = Path(__file__).parent      # the folder this file is in

logging.basicConfig(
    filename=folder / "cleaner.log",
    format="%(asctime)s %(levelname)s %(message)s",
)


class CustomerCleaner:
    def __init__(self):
        self.customers = []

    def find_error(self, row):
        """Return what is wrong with the row, or "" if it is valid."""
        if None in row or None in row.values():
            return "wrong number of values"
        if row["name"].strip() == "":
            return "name is empty"
        if "@" not in row["email"]:
            return "email is not valid"
        if not row["phone"].isdigit() or len(row["phone"]) != 10:
            return "phone must have 10 digits"
        if not row["age"].isdigit():
            return "age is not a number"
        if int(row["age"]) > 120:
            return "age is above 120"
        return ""

    def read_csv(self, filename):
        with open(filename, encoding="utf-8-sig", newline="") as file:
            for row in csv.DictReader(file):
                error = self.find_error(row)
                if error == "":
                    self.customers.append(row)
                else:
                    logging.warning("Customer %s rejected: %s", row["customer_id"], error)

    def save_json(self, filename):
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(self.customers, file, indent=2, ensure_ascii=False)


def main(csv_file, json_file):
    cleaner = CustomerCleaner()
    try:
        cleaner.read_csv(csv_file)
        cleaner.save_json(json_file)
        print("Saved", len(cleaner.customers), "customers")
    except FileNotFoundError:
        logging.error("File not found: %s", csv_file)
        print("Error: file not found")
    except UnicodeDecodeError:
        logging.error("File is not UTF-8 text: %s", csv_file)
        print("Error: file is not UTF-8 text")
    except KeyError as column:
        logging.error("Missing column: %s", column)
        print("Error: missing column", column)


if __name__ == "__main__":
    main(folder / "customers.csv", folder / "customers_clean.json")
