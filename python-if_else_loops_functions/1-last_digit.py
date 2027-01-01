#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
last_part = None
last_digit = number % 10 if number >= 0 else -(abs(number) % 10)
if last_digit == 0:
    last_part = "and is 0"
elif last_digit > 5:
    last_part = "and is greater than 5"
else:
    last_part = "and is less than 6 and not 0"
print(f"Last digit of {number} is {last_digit} {last_part}")
