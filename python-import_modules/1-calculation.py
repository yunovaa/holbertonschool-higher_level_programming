#!/usr/bin/python3
from calculator_1 import add, sub, mul, div

a = 10
b = 5

if __name__ == "__main__":
    d = {'+': add, '-': sub, '*': mul, '/': div}
    for i, j in d.items():
        print("{} {} {} = {}".format(a, i, b, j(a, b)))
