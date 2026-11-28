# Custom exception
class InvalidMarksError(Exception):
    pass

# Function to validate marks
def check_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100")
    elif marks >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")

# Input from user
try:
    marks = int(input("Enter student marks: "))
    check_marks(marks)

except InvalidMarksError as e:
    print("Invalid Marks Error:", e)

except ValueError:
    print("Please enter a valid number.")

finally:
    print("Program execution completed.")
