

try:
    numbers = iter([10, 20, 30])

    print(next(numbers))
    print(next(numbers))
    print(next(numbers))
    print(next(numbers))

except StopIteration:
    print("Error: No more items in the iterator.")
