# GPA Calculator

[![tests](https://github.com/Butt3rFLYX/GPACalculator/actions/workflows/tests.yml/badge.svg)](https://github.com/Butt3rFLYX/GPACalculator/actions/workflows/tests.yml)

This repository contains a simple command line GPA calculator written in Python. The script allows you to input letter grades and credit hours for your courses and calculates the weighted GPA.

## Usage

1. Run the script using Python: `python gpa_calculator.py`
2. Enter the number of courses when prompted.
3. For each course, enter the letter grade (A, B, C, D, or F) and the credit hours.
   If you type something invalid (for example `A-` or `three`), the program asks again instead of counting it wrongly.
4. The program will compute and display your GPA.

## Requirements

This script uses only built in Python functions and does not require any external libraries.

## Running the tests

```
python -m pip install pytest
python -m pytest
```
