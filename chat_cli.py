"""
Standalone Terminal ChatBot Client
----------------------------------
Run with:
    python chat_cli.py

Type 'exit', 'quit', or 'bye' to stop the chat.
"""

from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer


def train_bot(bot: ChatBot) -> None:
    """Train the chatbot with a small conversation set."""
    trainer = ListTrainer(bot)

    conversations = [
        "Good morning! How are you doing?",
        "I am doing very well, thank you for asking.",
        "You're welcome.",
        "Do you like hats?",
        "Yes, hats are fun. Do you have a favorite kind?",
        "I like baseball caps.",
        "Nice choice! Baseball caps are practical.",
        "What is your name?",
        "I am TerminalBot. What is your name?",
    ]

    trainer.train(conversations)


def main() -> None:
    print("Initializing chatbot...")

    bot = ChatBot(
        name="TerminalBot",
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        database_uri="sqlite:///terminal_bot.sqlite3",
        logic_adapters=[
            "chatterbot.logic.MathematicalEvaluation",
            "chatterbot.logic.TimeLogicAdapter",
            "chatterbot.logic.BestMatch",
        ],
    )

    train_bot(bot)

    print("\nTerminalBot is ready! Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("user: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nbot: Goodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in {"exit", "quit", "bye"}:
            print("bot: Goodbye!")
            break

        response = bot.get_response(user_input)
        print(f"bot: {response}")


if __name__ == "__main__":
    main()
