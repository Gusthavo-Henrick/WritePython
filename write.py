from os import system
from time import sleep

string = input('Insira a palavra para testar: ')
string_index = 0

LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890ÕÔÃÇ'
letter_index = 0

actual_word = ''

while True:
    sleep(0.02)
    system('cls')
    print(actual_word, end='')
    try:
        string[string_index]
    except IndexError:
        exit()

    try:
        LETTERS[letter_index]
    except IndexError:
        print('\nInvalid character: ', string[string_index])
        exit()

    if LETTERS[letter_index].lower() == string[string_index].lower():
        actual_word += string[string_index]
        letter_index = 0
        string_index += 1
    else:
        print(LETTERS[letter_index], end='')
        letter_index += 1