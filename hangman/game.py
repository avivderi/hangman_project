from words import word_ran, str_secret_word
from input_output import user_input
def play_game():
    choises = 10
    letters_used = []
    secret_word = word_ran()
    list_public_word = str_secret_word(secret_word)
    public_word = "".join(list_public_word)

    while choises != 0:
        while public_word != secret_word:
            print(" ".join(list_public_word))
            print(f"the list of letters used is: {" , ".join(letters_used)}")
            user_choise = user_input()
            if user_choise in letters_used:
                print("You have already used the letter you chose")
            else:
                for index, note in enumerate(secret_word):
                    if note == user_choise:
                        print("You did it!!")
                        list_public_word.insert(index, note)
                    else:
                        print("You didn't make it!!")
                letters_used.append(note)
                choises -= 1
        print("Well done, you won!!!",
              "the word was {secret_word}")
            

    

