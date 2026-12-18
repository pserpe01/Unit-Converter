# Consts
KILOMETERS_PER_MILE = 1.609344
METER_PER_FEET = 0.3048
CENTIMETERS_PER_INCHES = 2.54

def kilometers_to_miles(kilometers):
    return kilometers / KILOMETERS_PER_MILE

def miles_to_kilometers(miles):
    return miles * KILOMETERS_PER_MILE

def meters_to_feet(meters):
    return meters / METER_PER_FEET

def feet_to_meters(feet):
    return feet * METER_PER_FEET

def centimeters_to_inches(centimeters):
    return centimeters / CENTIMETERS_PER_INCHES

def inches_to_centimeters(inches):
    return inches * CENTIMETERS_PER_INCHES
