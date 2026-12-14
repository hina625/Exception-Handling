

try:
    marks = 30

    assert marks >= 40, "You are not passed"

    print("You passed!")

except AssertionError as e:
    print("Error:", e)
