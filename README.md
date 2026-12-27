# GPA Calculator

[![tests](https://github.com/Butt3rFLYX/GPACalculator/actions/workflows/tests.yml/badge.svg)](https://github.com/Butt3rFLYX/GPACalculator/actions/workflows/tests.yml)

This repository contains a simple command line GPA calculator written in Python. The script allows you to input letter grades and credit hours for your courses and calculates the weighted GPA.

## Usage

1. Run the script using Python: `python gpa_calculator.py`
2. Enter the number of courses when prompted.
3. For each course, enter the letter grade (for example `B`, `A-` or `C+`) and the credit hours.
   If you type something invalid (for example `E` or `three`), the program asks again instead of counting it wrongly.
4. The program will compute and display your GPA.

## Grade points

| Grade | + | plain | - |
|---|---|---|---|
| A | 4.0 | 4.0 | 3.7 |
| B | 3.3 | 3.0 | 2.7 |
| C | 2.3 | 2.0 | 1.7 |
| D | 1.3 | 1.0 | 0.7 |
| F | | 0.0 | |

This is a common 4.0 scale, but schools differ. If yours uses other values, change `GRADE_POINTS` at the top of `gpa_calculator.py`.

## Requirements

This script uses only built in Python functions and does not require any external libraries.

## Running the tests

```
python -m pip install pytest
python -m pytest
```
