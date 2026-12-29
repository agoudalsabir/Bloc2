first = float(input("enter a number: "))
second = float(input("enter a second number: "))

if (first < 0 and second > 0 ) or (first > 0 and second < 0):
    print("Negative product")
elif (first > 0 and second > 0) or (first < 0 and second < 0):
    print("Positive Product")
else:
    print("Void Product")