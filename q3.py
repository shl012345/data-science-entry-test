def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    if type(dct) != dict:
        print("Error: The first argument must be a dictionary.")
        return -1
    else:
        if key in dct:        # check the key exists in dct
            print("Original value for", key, ":", dct[key])
            dct[key] = value  # update new key value
        return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26
print(update_dictionary({}, "name", "Alice"))
print(update_dictionary({"age": 25}, "age", 26))
print(update_dictionary("dictionary", "key", "value"))