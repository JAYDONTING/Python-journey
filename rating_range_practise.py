while True:   
    try:
        rating=int(input("Enter a new rating:"))
    except ValueError:
        print("Enter a valid number.")
        continue

    if rating in range(1,11):
        print("New rating uploaded successfully!")
        break
    else:
        print("Invalid rating.")
    

