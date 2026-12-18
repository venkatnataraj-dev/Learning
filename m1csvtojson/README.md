# Data Cleaning Script

Reads customers from a CSV file, removes invalid rows and saves the valid rows as JSON.

## Run

Requires Python 3. Nothing else to install.

```
python cleaner.py
```

| File | Purpose |
|---|---|
| `customers.csv` | Input |
| `customers_clean.json` | Output: valid customers |
| `cleaner.log` | Rejected rows with the reason, and file errors |

The sample input has 7 customers: 4 are saved and 3 are rejected.

## Validation rules

- Every column has a value in the row
- `name` is not empty
- `email` contains `@`
- `phone` has exactly 10 digits
- `age` is a whole number from 0 to 120

Duplicate IDs and the format of `signup_date` are not checked.

## Bad input files

To try one, change `customers.csv` in the last line of `cleaner.py` to its name.

| File | Result |
|---|---|
| `bad_empty.csv` | `Saved 0 customers`; the output is an empty list |
| `bad_columns.csv` | `Error: missing column 'email'`; the output is not changed |
| `bad_encoding.csv` | `Error: file is not UTF-8 text`; the output is not changed |
