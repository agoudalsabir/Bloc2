volume = int(input("Enter the volume: "))

if volume < 0:
    print("Enter a positive number !")
elif volume <= 6:
    result = 2 * volume
    print(f'To pay : {result:.2f} DH')
elif volume > 6:
    new = volume - 6
    result = 6 * 2
    if new >= 1 and new <= 14:
        result = (new * 5) + result
        print(f'To pay : {result:.2f} DH')
    elif new > 14:
        result = (14 * 5) + result
        new -= 14
        result = (8 * new) + result
        print(f'To pay : {result:.2f} DH')
