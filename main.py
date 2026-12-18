# IMPORTS
import math

from converters import distance
from converters import temperature
from converters import weight

# Consts temp limit
MIN_CELSIUS = -273.15
MIN_FAHRENHEIT = -459.67
MIN_KELVIN = 0

# Conversion dictionaries
DISTANCE_CONVERSIONS = {
    1: ("Kilometers to Miles", distance.kilometers_to_miles, "km", "mi", 0),
    2: ("Miles to Kilometers", distance.miles_to_kilometers, "mi", "km", 0),
    3: ("Meters to Feet", distance.meters_to_feet, "m", "ft", 0),
    4: ("Feet to Meters", distance.feet_to_meters, "ft", "m", 0),
    5: ("Centimeters to Inches", distance.centimeters_to_inches, "cm", "in", 0),
    6: ("Inches to Centimeters", distance.inches_to_centimeters, "in", "cm", 0)
}

TEMPERATURE_CONVERSIONS = {
    1: ("Celsius to Fahrenheit", temperature.celsius_to_fahrenheit, "°C", "°F", MIN_CELSIUS),
    2: ("Fahrenheit to Celsius", temperature.fahrenheit_to_celsius, "°F", "°C", MIN_FAHRENHEIT),
    3: ("Celsius to Kelvin", temperature.celsius_to_kelvin, "°C", "K", MIN_CELSIUS),
    4: ("Kelvin to Celsius", temperature.kelvin_to_celsius, "K", "°C", MIN_KELVIN),
    5: ("Fahrenheit to Kelvin", temperature.fahrenheit_to_kelvin, "°F", "K", MIN_FAHRENHEIT),
    6: ("Kelvin to Fahrenheit", temperature.kelvin_to_fahrenheit, "K", "°F", MIN_KELVIN)
}

WEIGHT_CONVERSIONS = {
    1: ("Kilograms to Pounds", weight.kilograms_to_pounds, "kg", "lb", 0),
    2: ("Pounds to Kilograms", weight.pounds_to_kilograms, "lb", "kg", 0),
    3: ("Grams to Ounces", weight.grams_to_ounces, "g", "oz", 0),
    4: ("Ounces to Grams", weight.ounces_to_grams, "oz", "g", 0)
}



# Main menu
def display_main_menu():
    print("================================")
    print("         UNIT CONVERTER")
    print("================================")
    print("\n1. Distance")
    print("2. Temperature")
    print("3. Weight")
    print("0. Exit")
    

    # Display conversion menu dynamically
def display_conversion_menu(title, conversions):
    print("\n=======================================")
    print(f"         {title.upper()} CONVERTER")
    print("=======================================")

    for option, conversion in conversions.items():
        print(f"{option}. {conversion[0]}")

    print("0. Back to main menu")

    
# Validate menu options
def get_menu_option(message, valid_options):
    while True:
        try:
            option = int(input(message))

            if option in valid_options:
                return option

            print("Error: Invalid option.")

        except ValueError:
            print("Error: Please enter a valid number.")    
    
    
# Get and validate user input
def get_user_input(message, minimum_value):
    while True:
        try:
            value = float(input(message))

            if not math.isfinite(value):
                print("Error: Please enter a finite number.")
                continue

            if value >= minimum_value:
                return value

            print(
                f"Error: Value must be greater than "
                f"or equal to {minimum_value}."
            )

        except ValueError:
            print("Error: Please enter a valid number.")


# Validate continuation input
def ask_to_continue():
    while True:
        choice = input("\nWould you like to convert again? (y/n): ").strip().lower()
        
        if choice in ('y', 'n'):
            return choice
        
        print("Error: Please enter 'y' or 'n'." )  
    
    
# Generic conversion handler
def handle_conversion(title, conversions):
    while True:
        display_conversion_menu(title, conversions)

        valid_options = [0] + list(conversions.keys())

        option = get_menu_option(
            "\nSelect a conversion: ",
            valid_options
        )

        if option == 0:
            return

        name, conversion_function, source_unit, target_unit, minimum_value = (
            conversions[option]
        )

        user_value = get_user_input(
            f"\nEnter the value in {source_unit}: ",
            minimum_value
        )

        result = conversion_function(user_value)

        if not math.isfinite(result):
            print("Error: Conversion result is too large.")
            continue

        print(
            f"\nResult: {user_value:.2f} {source_unit} = "
            f"{result:.2f} {target_unit}"
        )

        if ask_to_continue() == "n":
            return   
    
    
# Distance conversion handler
def handle_distance_conversion():
    handle_conversion("Distance", DISTANCE_CONVERSIONS)


# Temperature conversion handler
def handle_temperature_conversion():
    handle_conversion("Temperature", TEMPERATURE_CONVERSIONS)


# Weight conversion handler
def handle_weight_conversion():
    handle_conversion("Weight", WEIGHT_CONVERSIONS)

# Main function
def main():
    while True:
        display_main_menu()

        menu_option = get_menu_option(
            "\nSelect a category: ",
            [0, 1, 2, 3]
        )

        match menu_option:
            case 0:
                break

            case 1:
                handle_distance_conversion()

            case 2:
                handle_temperature_conversion()

            case 3:
                handle_weight_conversion()

    print("\nBye!")


# Entry point
if __name__ == "__main__":
    main()