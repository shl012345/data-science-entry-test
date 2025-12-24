def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    if type(num) != int and type(num) != float or type(divisor) != int and type(divisor) != float:
        print("Error: Both arguments must be numeric.")
        return -1
    else:
        if num % divisor == 0:  # remainder of num divided by divisor is 0 
            return True
        else:
            return False


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3
print(check_divisibility(10, 2))
print(check_divisibility(7, 3))
print(check_divisibility("10", 2))