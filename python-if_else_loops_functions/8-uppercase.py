#!/usr/bin/python3
def uppercase(str):
    new_word = ''
    for s in str:
        if ord(s) >= ord('a') and ord(s) <= ord('z'):
            new_word += chr(ord(s)-32)
        else:
            new_word += s
    print("{}".format(new_word))
