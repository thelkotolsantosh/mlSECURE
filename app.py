import argparse
import csv


def identifiers(path, key):
    with open(path, newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if (reader.fieldnames or []).count(key) != 1:
            raise ValueError(f"{path}: expected one column named {key}")
        values = set()
        for row in reader:
            value = (row[key] or "").strip()
            if not value:
                raise ValueError(f"{path}: missing identifier at line {reader.line_num}")
            values.add(value)
        return values


def main():
    parser = argparse.ArgumentParser(description="Check for shared entity IDs across two dataset splits.")
    parser.add_argument("train")
    parser.add_argument("test")
    parser.add_argument("--key", default="customer_id")
    args = parser.parse_args()
    try:
        overlap = identifiers(args.train, args.key) & identifiers(args.test, args.key)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(f"Shared identifiers: {len(overlap)}")
    raise SystemExit(int(bool(overlap)))


if __name__ == "__main__":
    main()
