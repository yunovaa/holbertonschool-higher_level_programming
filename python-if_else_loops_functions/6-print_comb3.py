#!/usr/bin/python3
for i in range(10):
    for j in range(10): 
        if i != j and j > i:
            if j == 9 and i == 8:
                print("{}{}".format(i, j))
                continue
            print("{}{}, ".format(i, j), end="")
