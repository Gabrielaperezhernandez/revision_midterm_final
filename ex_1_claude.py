def get_multiple_of_six():
    """
    Forces the user to enter a multiple of 6.
    Uses a while loop to keep asking until a valid input is given.
    Uses try/except to catch invalid inputs that are not numbers.
    Uses the modulo operator (%) to check if the number is a multiple of 6.
    :return: the valid multiple of 6 entered by the user
    """
    while True:
        try:
            number = int(input("Please enter a multiple of 6: "))
            if number % 6 == 0:
                return number
            else:
                print("That is not a multiple of 6. Please try again.")
        except ValueError:
            print("That is not a valid number. Please try again.")

result = get_multiple_of_six()
print("You entered:", result)



