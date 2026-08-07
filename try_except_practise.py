while True:
    try:
        age=int(input("What's ur age?"))
        print(f"You are {age} years old.")
        break
    except ValueError:
        print('Invalid age!')
