def user_input():
    while True:
        user_letter = input("select a letter (a-z): ")
        if len(user_letter) > 1:
            print("Error!")
        elif user_letter.isdigit():
            print("Error!")
        else:
            return user_letter
        
