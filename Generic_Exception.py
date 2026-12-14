
# Generic Exception

try:
    a = 10
    b = 0

    result = a / b
    print(result)

except Exception as e:
    print("Something went wrong:", e)
