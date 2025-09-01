# nothing_bot.py
class NothingBot:
    def __init__(self):
        self.name = "NothingBot"

    def respond(self, command):
        messages = [
            "nothing.",
            "welcome to nothing",
            "life = null",
            "lost in nothing",
            "loading… nothing"
        ]
        import random
        return random.choice(messages)

if __name__ == "__main__":
    bot = NothingBot()
    print("NothingBot is online. Type anything:")
    while True:
        cmd = input(">> ")
        print(bot.respond(cmd))
