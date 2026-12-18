# Consts
KILOGRAMS_PER_POUNDS = 0.45359237
GRAMS_PER_OUNCES = 28.349523125


def kilograms_to_pounds(kilograms):
    return kilograms / KILOGRAMS_PER_POUNDS

def pounds_to_kilograms(pounds):
    return pounds * KILOGRAMS_PER_POUNDS

def grams_to_ounces(grams):
    return grams / GRAMS_PER_OUNCES

def ounces_to_grams(ounces):
    return ounces * GRAMS_PER_OUNCES