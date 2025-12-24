def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
        # check x and y must be either an integer/float data type
    if type(x) == int or type(x) == float and type(y) == int or type(y) == float:    
        # reassign, print and return the swapped x and y values
        x, y = y, x 
        print("swap: x =", x, ", y =", y)
        return x, y
    else: # else print swap failed and return -1
        print("Error: Both arguments must be numeric")
        return -1


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

var1 = "Apple"
var2 = 10
result = swap(var1, var2)
if result != -1:
  var1, var2 = result

var1 = 9
var2 = 17
result = swap(var1, var2)
if result != -1:
  var1, var2 = result