# CFUcalc

### Current Version: 1.1

A Python-based Colony Forming Unit (CFU) calculator for microbiologists.

## Features

- Accepts only valid plate counts between 30–300 colonies, following standard CFU counting guidelines.
- Displays TFTC (Too Few To Count) and TNTC (Too Numerous To Count) warnings for invalid plate counts.
- Rejects invalid inputs such as letters, symbols, and other non-numeric entries.
- Validates user input before performing calculations.


## Python Concepts Used

- User input (`input()`)
- Conditional statements (`if`, `elif`, `else`)
- Exception handling (`try`, `except`)
- `while` loops
- Arithmetic operations
- Comparison and logical operators
- String methods (`.isdigit()`)
- String formatting (f-strings)
- Input validation


## How to Use

Enter a valid plate count, dilution factor, and inoculum volume, pressing Enter after each input. CFUcalc will automatically calculate the CFU/mL.

### Welcome screen

<img width="1157" height="253" alt="CFUcalc v1 1screenshot" src="https://github.com/user-attachments/assets/3b723103-e620-4773-92a2-987aa6d01fff" />


### Demo

<img width="1146" height="452" alt="CFUcalc v1 1demo" src="https://github.com/user-attachments/assets/2a13668a-6249-435a-9b14-3ed2e0a799ee" />

## Benchmark

**Objective:** Compare the time required to calculate CFU/mL values for 10 samples using **CFUcalc** and a **Casio fx Series scientific calculator**. Each method was tested three times, and the average time was calculated.

| Method                                  | Run 1 | Run 2 | Run 3 | Average |
| --------------------------------------- | ----: | ----: | ----: | ------: |
| CFUcalc                                 | 83 s  | 82 s  | 81 s  | **82.0 s** |
| Scientific Calculator (Casio fx Series) | 108 s | 114 s | 101 s | **107.67 s** |

CFUcalc completed the calculations in **82.0 seconds** on average, compared with **107.67 seconds** using a Casio fx Series scientific calculator, representing an approximate **24%** reduction in calculation time.

> **Note:** For larger datasets (approximately 50 or more samples), spreadsheet software such as Microsoft Excel would generally be a more practical choice than performing calculations individually with a scientific calculator.

## Future Improvements

- Display calculated CFU values in scientific notation.
- Support simultaneous calculations for multiple samples.
