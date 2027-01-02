#!/usr/bin/python3
import sys

args = sys.argv

if __name__ == "__main__":
    l = len(args) - 1
    if l == 0:
        print("0 arguments.")
    elif l == 1:
        print("1 argument:")
    else:
        print("{} arguments:".format(l))

    for i, arg in enumerate(args[1:], start=1):
        print(f"{i}: {arg}")
