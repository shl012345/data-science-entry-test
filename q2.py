def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    if type(lst) != list:
        print("Error: The first argument must be a list.")
        return -1
    else:
        i = 0                         # list index
        for val in lst:               # iterate thru the items in a given list       
            if val == find_val:       # check list item value matches with find_val
                lst[i] = replace_val  # replace list item value with replace_val
            i = i + 1                 # increment list index
        return lst


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"
print(find_and_replace([1, 2, 3, 4, 2, 2], 2, 5))
print(find_and_replace(["apple", "banana", "apple"], "apple", "orange"))
print(find_and_replace("list", 2, 5))