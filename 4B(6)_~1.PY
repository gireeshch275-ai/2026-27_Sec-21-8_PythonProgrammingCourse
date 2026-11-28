class InvalidSpeedError(Exception):
    pass

try:
    speed = float(input("Enter vehicle speed (km/h): "))

    if speed < 0 or speed > 120:
        raise InvalidSpeedError

    print("Valid vehicle speed:", speed, "km/h")

except InvalidSpeedError:
    print("InvalidSpeedError: Speed must be between 0 and 120 km/h.")

except ValueError:
    print("Error: Please enter numbers only.")