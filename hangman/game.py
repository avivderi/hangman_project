from words import word_ran, str_secret_word

def play_game():
    choises = 10
    letters_used = []
    secret_word = word_ran()
    list_public_word = str_secret_word(secret_word)

    while choises != 0:
        print(" ".join(list_public_word))
        print(f"the list of letters used is: {" , ".join(letters_used)}")
