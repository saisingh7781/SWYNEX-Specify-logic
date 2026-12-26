import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "output" / "truth-table.csv"

def digital_controller(reset, enable, input_a, input_b):
    # Reset has highest priority
    if reset == 1:
        return 0

    # Controller disabled
    if enable == 0:
        return 0

    # AND operation
    return input_a & input_b

def main():
    total = 0
    passed = 0

    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(INPUT_FILE, "r", newline="") as source, \
         open(OUTPUT_FILE, "w", newline="") as destination:

        reader = csv.DictReader(source)

        fields = reader.fieldnames + [
            "observed_output",
            "match_status"
        ]

        writer = csv.DictWriter(destination, fieldnames=fields)
        writer.writeheader()

        for row in reader:
            reset = int(row["reset"])
            enable = int(row["enable"])
            a = int(row["input_a"])
            b = int(row["input_b"])
            expected = int(row["expected_output"])

            observed = digital_controller(
                reset, enable, a, b
            )

            status = "PASS" if observed == expected else "FAIL"

            row["observed_output"] = observed
            row["match_status"] = status

            writer.writerow(row)

            total += 1

            if status == "PASS":
                passed += 1

            print(
                f'{row["case_id"]} | '
                f'Expected: {expected} | '
                f'Observed: {observed} | {status}'
            )

    print("\nSimulation completed")
    print(f"Total cases: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")
    print(f"Output saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()