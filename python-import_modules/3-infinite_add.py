#!/usr/bin/python3
import sys

args = sys.argv

if __name__ == "__main__":
    sum = 0
    if len(args) > 1:
        for i in args[1:]:
            sum += int(i)
    print(sum)
