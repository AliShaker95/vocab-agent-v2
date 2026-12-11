import sys

from app.cost_tracker import resume_cycle_count
from app.sessions import handle_message
from app.tools import VOCAB_LIST

LEVELS = VOCAB_LIST.keys()


def main():
    resume_cycle_count()
    user_input = "Give me a vocabulary item to learn."

    while True:
        result = handle_message(1, user_input)
        print(result["reply"])

        user_input = input('Type your message here:\nType "quit" anytime to quit.\n')
        while not user_input.strip():
            user_input = input("Type a valid input!\n")

        if user_input.lower().strip() == "quit":
            break


if __name__ == "__main__":
    main()
