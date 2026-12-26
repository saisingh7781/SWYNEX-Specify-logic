import csv
from pathlib import Path
from controller import digital_controller

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "output" / "validation-results.csv"


def validate_inputs(reset, enable, a, b):
    values = [reset, enable, a, b]

    if any(value is None for value in values):
        return "Rejected: Missing input"

    if any(type(value) is not int or value not in (0, 1)
           for value in values):
        return "Rejected: Non-binary input"

    return digital_controller(reset, enable, a, b)


tests = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "inputs": (0, 1, 1, 1),
        "expected": 1
    },
    {
        "test_id": "T02",
        "test_case": "Missing input",
        "inputs": (0, 1, None, 1),
        "expected": "Rejected: Missing input"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "inputs": (0, 1, 2, 1),
        "expected": "Rejected: Non-binary input"
    }
]

OUTPUT_FILE.parent.mkdir(exist_ok=True)

with open(OUTPUT_FILE, "w", newline="") as file:
    fields = [
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for test in tests:
        observed = validate_inputs(*test["inputs"])

        status = (
            "PASS" if observed == test["expected"]
            else "FAIL"
        )

        evidence = f'Input: {test["inputs"]}; Result: {observed}'

        writer.writerow({
            "test_id": test["test_id"],
            "test_case": test["test_case"],
            "expected": test["expected"],
            "observed": observed,
            "pass_fail": status,
            "evidence": evidence
        })

        print(
            f'{test["test_id"]} | {test["test_case"]} | '
            f'Observed: {observed} | {status}'
        )

print(f"\nValidation results saved to: {OUTPUT_FILE}")