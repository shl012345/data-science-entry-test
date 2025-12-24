def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    if type(s) != str:
        print("Error: The first argument must be a string.")
        return -1
    else:
        # create a slice that start at the end of the string, move one-step backwards till end at position 0
        modified_string = s[::-1]
        return modified_string


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
print(string_reverse("Hello World"))
print(string_reverse("Python"))
print(string_reverse(123))