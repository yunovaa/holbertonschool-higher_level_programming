#!/usr/bin/python3
import sys

args = sys.argv

if __name__ == "__main__":
    len_of_args = len(args) - 1
    if len_of_args == 0:
        print("0 arguments.")
    elif len_of_args == 1:
        print("1 argument:")
    else:
        print("{} arguments:".format(len_of_args))

    for i, arg in enumerate(args[1:], start=1):
        print(f"{i}: {arg}")
