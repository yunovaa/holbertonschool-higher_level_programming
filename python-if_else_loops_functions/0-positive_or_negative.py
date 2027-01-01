#!/usr/bin/python3
import random
number = random.randint(-10, 10)
is_positive = "positive" if number > 0 else "negative" if number < 0 else "zero"
print(f"{number} is {is_positive}")
