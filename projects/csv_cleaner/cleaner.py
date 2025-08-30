import csv
import sys

def clean_cell(s: str) -> str:
    return s.strip()

def clean_row(row: dict) -> dict:
    return {k: clean_cell(v) for k, v in row.items()}

def main():
    if len(sys.argv) != 3:
        print("Usage: python cleaner.py <input.csv> <output.csv>")
        sys.exit(1)

    src, dst = sys.argv[1], sys.argv[2]
    with open(src, newline="", encoding="utf-8") as f_in, \
         open(dst, "w", newline="", encoding="utf-8") as f_out:
        reader = csv.DictReader(f_in)
        writer = csv.DictWriter(f_out, fieldnames=reader.fieldnames)
        writer.writeheader()
        for row in reader:
            writer.writerow(clean_row(row))

if __name__ == "__main__":
    main()
