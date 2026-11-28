# Custom exception
class InvalidSpeedError(Exception):
    pass

# Function to check vehicle speed
def check_speed(speed):
    if speed < 0 or speed > 120:
        raise InvalidSpeedError("Speed must be between 0 and 120 km/h")
    else:
        print("Valid vehicle speed:", speed, "km/h")

# Input from user
try:
    speed = int(input("Enter vehicle speed: "))
    check_speed(speed)

except InvalidSpeedError as e:
    print("Invalid Speed Error:", e)

except ValueError:
    print("Please enter a valid number.")
