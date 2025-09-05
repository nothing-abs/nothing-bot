# nothing_bot.py
# Author: Nothing Labs
# Description: A mysterious bot that responds with... nothing.

import random

responses = [
    "nothing.",
    "welcome to nothing",
    "enter nothing",
    "exit = nothing",
    "U are nothing",
    "game over = nothing",
    "no hope, only nothing",
    "nothing inside",
    "life = null",
    "no way out",
    "glitch into nothing",
    "delete all",
    "nothing speaks",
    "white noise",
    "lost in nothing",
    "loading… nothing",
    "nothing forever"
]

print("NothingBot is online. Type anything:")

while True:
    user_input = input(">> ")
    if user_input.lower() in ["quit", "exit"]:
        print("Goodbye… nothing.")
        break
    print(random.choice(responses))
