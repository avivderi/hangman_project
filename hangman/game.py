from words import word_ran, str_secret_word
from input_output import user_input
def play_game():
    choises = 10
    letters_used = []
    secret_word = word_ran()
    list_public_word = str_secret_word(secret_word)
    public_word = "".join(list_public_word)

    while True:
        print( )
        print(f"the word secret is: {" ".join(list_public_word)}")
        print(f"the list of letters used is: {letters_used}")
        user_choise = user_input()
        if user_choise in letters_used:
            print("You have already used the letter you chose")
        else:
            for index, note in enumerate(secret_word):
                if note in public_word:
                    continue
                elif note != user_choise:
                    continue
                else:
                    list_public_word[index] = note
            if user_choise in secret_word:
                print("You did it!!")
            else:
                print("You didn't make it!!")
            letters_used.append(user_choise)
            choises -= 1
            print(f"You have {choises} more attempts left.")

        if choises == 0:
            print("You've run out of attempts...", "the word was {secret_word}")
            break
        if public_word == secret_word:
            print(f"Well done, you won!!!", "the word was {secret_word}")
            break
            

    

