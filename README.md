# CFUcalc v1.0 

A Python-based Colony Forming Unit (CFU) calculator for microbiologists.

## Features

- Accepts only valid plate counts between 30–300 colonies, following standard CFU counting guidelines.
- Displays TFTC (Too Few To Count) and TNTC (Too Numerous To Count) warnings for invalid plate counts.
- Rejects invalid inputs such as letters, symbols, and other non-numeric entries.
- Validates user input before performing calculations.


## Python Features Used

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

<img width="1145" height="153" alt="CFUcalc_1 0 screenshot" src="https://github.com/user-attachments/assets/29525e8f-2e54-4478-ba37-2d57d5d40ac7" />

### Demo

<img width="1156" height="472" alt="CFUcalc_v1 0gif" src="https://github.com/user-attachments/assets/2e277dbf-2f9b-4d28-83ff-6ceef4cca736" />


## Future Improvements

- Display calculated CFU values in scientific notation.
- Support simultaneous calculations for multiple samples.
