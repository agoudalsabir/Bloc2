first = float(input("Enter a number: "))
second = float(input("Enter another number: "))
third = float(input("Enter a third number: "))

if first == 0 or second == 0 or third == 0:
    print("Void")
elif ((first > 0 and second > 0 and third > 0) 
      or (first < 0 and second < 0 and third > 0)
       or (first > 0 and second < 0 and third < 0) 
       or (first < 0 and second > 0 and third < 0)):
    print("Positive")
else:
    print("Negative")