# Python Unit Converter

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-CLI-blue)
![Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)

## Description

A command-line unit converter developed in Python that allows users to convert values between different units of temperature, distance, and weight.

This is the second project in my Python learning roadmap. It focuses on modular programming, code reusability, input validation, and reducing code duplication through reusable functions and dynamic menus.

## Features

- 16 unit conversions across three categories.
- Interactive command-line menus generated dynamically from dictionaries.
- Support for decimal values and negative temperatures within physical limits.
- Validation of menu options and numeric inputs.
- Prevention of negative distances, negative weights, and temperatures below absolute zero.
- Rejection of non-finite numeric inputs, such as infinity and NaN.
- Conversion results formatted to two decimal places.
- Multiple conversions without restarting the application.
- Modular project structure with reusable conversion functions.

## Supported Conversions

| Category | Units | Directions |
| --- | --- | --- |
| Temperature | Celsius (°C) and Fahrenheit (°F) | Both |
| Temperature | Celsius (°C) and Kelvin (K) | Both |
| Temperature | Fahrenheit (°F) and Kelvin (K) | Both |
| Distance | Kilometers (km) and miles (mi) | Both |
| Distance | Meters (m) and feet (ft) | Both |
| Distance | Centimeters (cm) and inches (in) | Both |
| Weight | Kilograms (kg) and pounds (lb) | Both |
| Weight | Grams (g) and ounces (oz) | Both |

## Technologies

- Python
- Git and GitHub

## Prerequisites

- Python 3.10 or higher
- Git (to clone the repository)

No external dependencies are required.

## Installation

Clone the repository, replacing `<https://github.com/pserpe01/Unit-Converter>` with the GitHub repository URL:

```bash
git clone <https://github.com/pserpe01/Unit-Converter.git>
```

Navigate to the project directory:

```bash
cd Unit-Converter
```

## Usage

Run the application:

```bash
python main.py
```

1. Select a conversion category from the main menu.
2. Select the desired conversion.
3. Enter a valid numeric value.
4. View the conversion result.
5. Enter `y` to perform another conversion in the same category, or `n` to return to the main menu.
6. Select `0` in the main menu to exit.

## Example

```text
================================
         UNIT CONVERTER
================================

1. Distance
2. Temperature
3. Weight
0. Exit

Select a category: 2

=======================================
         TEMPERATURE CONVERTER
=======================================
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Celsius to Kelvin
4. Kelvin to Celsius
5. Fahrenheit to Kelvin
6. Kelvin to Fahrenheit
0. Back to main menu

Select a conversion: 1

Enter the value in °C: 25

Result: 25.00 °C = 77.00 °F

Would you like to convert again? (y/n): n
```

## Project Structure

```text
python-unit-converter/
├── main.py
├── converters/
│   ├── __init__.py
│   ├── distance.py
│   ├── temperature.py
│   └── weight.py
├── README.md
└── .gitignore
```

| File | Responsibility |
| --- | --- |
| `main.py` | Handles menus, user interaction, input validation, and conversion selection. |
| `converters/__init__.py` | Defines the converters directory as a Python package. |
| `converters/distance.py` | Contains distance conversion functions and constants. |
| `converters/temperature.py` | Contains temperature conversion functions and constants. |
| `converters/weight.py` | Contains weight conversion functions and constants. |

## Input Validation

The application validates numeric inputs and enforces the following minimum values:

| Unit | Minimum value |
| --- | ---: |
| Celsius | -273.15 °C |
| Fahrenheit | -459.67 °F |
| Kelvin | 0 K |
| Distance and weight | 0 |

Invalid menu options and inputs display an error message and allow the user to try again.

## What I Learned

- Organizing Python code into modules and packages.
- Using `__init__.py` and importing functions from other modules.
- Understanding the purpose of `if __name__ == "__main__"`.
- Defining constants to avoid magic numbers.
- Reusing existing functions instead of duplicating conversion formulas.
- Using dictionaries, function references, and tuple unpacking.
- Generating menus dynamically and creating reusable input validation functions.
- Formatting numeric results using f-strings.
- Handling exceptions and validating physical limits.
- Working with Git branches and Conventional Commits.

## Future Improvements

- Add more conversion categories, such as time, speed, and volume.
- Allow users to configure the number of decimal places.
- Implement conversion history.
- Add automated unit tests.
- Develop a graphical or web-based user interface.

## Author

Pedro Serpe
