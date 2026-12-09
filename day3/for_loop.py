items = ['apple','banana','rotten egg','mango' ,'gun','orange']

for item in items:
    if item == "rotten egg":
        print("Remove that rotten egg!")
        continue

    elif item == "gun":
        print("Call the police and stop it for now!")
        break

    else:
        print(f"Selected items: {item}")