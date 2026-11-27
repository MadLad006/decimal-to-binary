# Decimal to Binary Converter

A simple Python program that converts non-negative decimal (base-10) integers into their binary (base-2) representation.

The program uses repeated division by 2 and remainder extraction to perform the conversion without relying on Python's built-in `bin()` function.

## Features

- Converts decimal integers into binary.
- Supports comma-separated inputs (e.g., `1,024`).
- Handles zero correctly.
- Rejects negative numbers.
- Handles invalid input using exception handling.

## Example

```text
Enter a decimal number: 1,024
Binary: 10000000000
```

## How It Works

The conversion algorithm follows these steps:

1. Divide the decimal number by 2.
2. Store the remainder.
3. Divide the quotient by 2 using integer division.
4. Repeat until the quotient is no longer greater than 1.
5. Append the final remainder.
6. Reverse the collected remainders to obtain the binary representation.

## Requirements

- Python 3.x

## How to Run

Clone the repository:

```bash
git clone https://github.com/MadLad006/decimal-to-binary.git
```

Navigate to the project directory:

```bash
cd decimal-to-binary
```

Run the script:

```bash
python decimal_to_binary.py
```

## Concepts Used

- Functions
- While loops
- For loops
- Lists
- List indexing
- Integer division (`//`)
- Modulo operator (`%`)
- Exception handling (`try/except`)
- String methods (`replace()`)

## Author

[MadLad006](https://github.com/MadLad006)
