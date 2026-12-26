# Swynex Technologies – VLSI Design Internship

## Task 01: Specify Logic

### Objective
Design and functionally simulate a digital controller using the
supplied synthetic practice dataset. Derive the Boolean logic,
generate the truth table and validate the controller behavior.

### Tools Used
- Python 3
- Visual Studio Code
- CSV files

### Input Signals
- reset: Active-HIGH reset
- enable: Controller enable signal
- input_a: Binary input
- input_b: Binary input
- expected_output: Reference output supplied in the dataset

All digital signals are restricted to 0 and 1.

### Boolean Logic

Y = NOT(reset) AND enable AND input_a AND input_b

The output becomes HIGH only when reset is LOW, enable is HIGH,
and both input signals are HIGH.

### Clock and Reset Assumptions
- Assumed clock frequency: 100 MHz
- Assumed clock period: 10 ns
- Active clock edge: Rising edge
- Reset polarity: Active HIGH
- Assumed reset behavior: Synchronous
- Initial output: 0

The CSV contains no clock or timing information. These assumptions
describe the intended sequential design. The Python program performs
functional evaluation and does not simulate clock timing.

### Validation Tests
- T01: Normal input (0, 1, 1, 1)
- T02: Missing input (0, 1, None, 1)
- T03: Invalid binary input (0, 1, 2, 1)

The additional validation inputs are synthetic.

### How to Run

Run the truth-table simulation:

python controller.py

Run the validation tests:

python validation.py

### Output Files
- output/truth-table.csv: Generated truth table and comparison
  against the supplied expected outputs.
- output/validation-results.csv: Validation results containing
  expected values, observed values, pass/fail status and evidence.

### Limitations
- The project uses fictional practice data.
- Clock timing is not simulated.
- The design is not verified at gate or transistor level.
- Invalid input tests are synthetic.

### Conclusion
The project derives and evaluates the digital controller logic
from the supplied truth table. Actual verification results can be
reproduced by running the two Python programs.