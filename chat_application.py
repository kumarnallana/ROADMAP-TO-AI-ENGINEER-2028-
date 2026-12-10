
class ChatBot:

    def greet_user(self):
        self.user_name = input("Please enter your name?").strip()
        print(self.user_name)


if __name__ == "__main__":
    bot = ChatBot()
    bot.greet_user()
