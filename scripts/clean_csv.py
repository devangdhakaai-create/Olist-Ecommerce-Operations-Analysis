import csv
import sys
from pathlib import Path


def detect_and_convert(input_path: Path, output_path: Path):
    with input_path.open("r", encoding="utf-8", errors="replace") as f:
        sample = f.read(8192)
        f.seek(0)
        try:
            sniffer = csv.Sniffer()
            dialect = sniffer.sniff(sample)
            delimiter = dialect.delimiter
        except Exception:
            # fallback common delimiters
            for d in ['\t', ';', '|']:
                if d in sample:
                    delimiter = d
                    break
            else:
                delimiter = ','

        reader = csv.reader(f, delimiter=delimiter)
        with output_path.open("w", encoding="utf-8", newline='') as out_f:
            writer = csv.writer(out_f, delimiter=',', quoting=csv.QUOTE_MINIMAL)
            for row in reader:
                writer.writerow(row)


def main():
    cwd = Path(__file__).resolve().parents[1]
    default_input = cwd / "Data" / "olist.csv"
    default_output = cwd / "Data" / "olist_clean.csv"

    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_input
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else default_output

    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        sys.exit(1)

    detect_and_convert(input_path, output_path)
    print(f"Wrote cleaned CSV to: {output_path}")


if __name__ == "__main__":
    main()
