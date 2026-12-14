
# UnboundLocalError

def show_number():
    try:
        print(number)
        number = 50

    except UnboundLocalError:
        print("Error: Local variable used before assignment.")

show_number()
