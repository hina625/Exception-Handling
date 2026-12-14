
try:
    student = {
        "name": "Ali",
        "age": 20
    }

    print(student["city"])

except KeyError:
    print("Error: Dictionary key not found.")
