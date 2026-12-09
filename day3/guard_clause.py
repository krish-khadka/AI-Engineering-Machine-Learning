score = 0

if score < 0:
    print("Error:Score can't be less than 0")

elif score == 0:
    print("You most get atleast 1 if you attempt exam")
elif score > 100:
    print("Error:Score can't be more than 100")

elif score >=40:
    print("You passed!")
else:
    print("You failed!")