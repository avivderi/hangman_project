def user_input():
    while True:
        user_letter = input("select a letter (a-z): ")
        if len(user_letter) > 1:
            print(f"Error! {user_letter}")
        elif user_letter.isdigit:
            print(f"Error! {user_letter}")
        else:
            return user_letter
        
