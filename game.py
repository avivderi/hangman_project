from random import choice
from words import list_words

def word_ran():
    secret_word = choice(list_words)
    return secret_word

secret_word = word_ran()

def str_secret_word(secret_word):
    for _ in range(len(secret_word)):
        list_public_word.append("_")
    return list_public_word

list_public_word = str_secret_word(secret_word)
