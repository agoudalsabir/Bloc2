import sys

price = float(input("Counter price: "))
time = int(input("what is the time (hour only): "))

if time > 23 or time < 0:
    print("Enter a valid time, use 24h format !")
    sys.exit(0)
elif time >= 6 and time < 20:
    topay = price
elif time < 6 or time >= 20:
    topay = price * 1.5
print(f'To pay: {topay:.2f} DH')