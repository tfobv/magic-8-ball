import random
import sys
import time

answers = [
    "it is certain.",
    "It is decidedly so.",
    "Withut a doubt.",
    "Yes - definitely.",
    "You may rely on it.",
    "As I see it, yes.",
    "Most likely.",
    "Outlook good.",
    "Yes!",
    "Signs point to yes."
    "Reply hazy, try again.",
    "Ask again later.",
    "Better not tell you now.",
    "Cannot predict now.",
    "Concentrate and as again.",
    "Don't count on it.",
    "My reply is no.",
    "my sources say no.",
    "Outlook not so good.",
    "Very doubtful.",
]


def magic_ball():
  print("\n--- Magic 8 Ball ---")
  question = input("Ask a yes/no question (or type 'quit' to exit): ")

  if question.lower() == "quit":
    print("Goodbye!")
    sys.exit()

  print("Thinking...")
  time.sleep(1)
  print(f"Magic 8 Ball Says: {random.choice(answers)}\n")


if __name__ == "__main__":
  while True:
    magic_ball()
