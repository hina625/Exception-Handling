

import math

try:
    result = math.exp(1000)
    print(result)

except OverflowError:
    print("Error: Number is too large.")
