def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    if type(lst) != list:
        print("Error: The first argument must be a list.")
        return -1
    else:
        i = 0
        while i < len(lst): # iterate thru the index up to the length of a given list
            if type(lst[i]) != int and type(lst[i]) != float:
                print("Error: List item", lst[i], "must be numeric.")
                return -1
            elif lst[i] < 0:  # if list item value is negative
                return lst[i]
            i = i + 1
        return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]
print(find_first_negative([3, 5, -1, 7, -2, 8]))
print(find_first_negative([2, 10, 7, 0]))
print(find_first_negative("list"))
print(find_first_negative([2, 10, 7, "0"]))