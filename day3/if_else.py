score = -185
if score>=0:
    if score<=100:
        if score>=40:
            print("You passed!")
        else:
            print("Your failed!")
    else:
        print("Error: Marks can't be more than 100")
else:
    print("Error: Marks can't be less than 0")