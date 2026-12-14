


def my_function():
    my_function()

try:
    my_function()

except RecursionError:
    print("Error: Maximum recursion limit reached.")
