try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print(result)
except ZeroDivisionError:
    print("Number cannot be zero.")
except ValueError:
    print("Please enter a valid integer.")
finally:
    print("program is Over")
