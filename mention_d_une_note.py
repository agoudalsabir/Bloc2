rating = float(input("Rating out of 20: "))

if rating < 0 or rating > 20:
    print("Invalid note")
elif rating < 10:
    print("Not admitted")
elif rating > 9 and rating <= 11:
    print("Fair")
elif rating >= 12 and rating < 14:
    print("Pretty good")
elif rating >= 14 and rating < 16:
    print("Good")
elif rating >= 16:
    print("Alright")
