# Repair Parts Tally

Consolidate repair orders into a parts list and calculate shortages against available stock.

![Sample run from Repair Parts Tally](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Supply unique job IDs, per-job part quantities, and on-hand stock. Quantities are nonnegative whole numbers. Missing stock counts as zero.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.

## Report field `shoppingList`

Lists only parts to purchase and their net quantities after pooling jobs. Input files can use UTF-8 with or without a byte order mark.
