from random import choice

list_words = [
    "banana",
    "telephone",
    "plane"
    ]


def word_ran():
    secret_word = choice(list_words)
    return secret_word

def str_secret_word(secret_word):
    list_public_word = []
    for _ in range(len(secret_word)):
        list_public_word.append("_")
    return list_public_word