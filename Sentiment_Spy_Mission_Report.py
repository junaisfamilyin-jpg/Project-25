from datetime import datetime
from textblob import TextBlob


GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def analyze_sentiment(message):
    polarity = TextBlob(message).sentiment.polarity
    if polarity > 0.25:
        return "positive", polarity
    elif polarity < -0.25:
        return "negative", polarity
    else:
        return "neutral", polarity


def show_summary(counts):
    total = sum(counts.values())
    print("\nMission Summary:")
    print(f"Positive messages: {counts['positive']}")
    print(f"Negative messages: {counts['negative']}")
    print(f"Neutral messages: {counts['neutral']}")
    print(f"Total messages: {total}")


def show_history(history):
    print("\nConversation History:")
    if len(history) == 0:
        print("No messages have been analyzed yet.")
    else:
        for number, item in enumerate(history, 1):
            print(
                f"{number}. {item['message']} - {item['sentiment']} ({item['polarity']:.2f})")


def show_help():
    print("\nCommands:")
    print("summary - view sentiment totals")
    print("history - view conversation history")
    print("reset   - clear all collected data")
    print("help    - view the commands")
    print("exit    - save the mission report and quit")


def save_report(counts, history):
    with open("mission_report.txt", "w", encoding="utf-8") as report:
        report.write("Mission Report:\n")
        report.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        report.write(f"Positive messages: {counts['positive']}\n")
        report.write(f"Negative messages: {counts['negative']}\n")
        report.write(f"Neutral messages: {counts['neutral']}\n")
        report.write(f"Total messages: {sum(counts.values())}\n")
        report.write("\nConversation History:\n")
        if len(history) == 0:
            report.write("No messages were analyzed.\n")
        else:
            for number, item in enumerate(history, 1):
                report.write(
                    f"{number}. {item['message']} - {item['sentiment']} ({item['polarity']:.2f})\n")


def main():
    counts = {"positive": 0, "negative": 0, "neutral": 0}
    history = []
    print("Sentiment Spy: Mission Report")
    print("Enter a message for analysis or type help to see the commands.")

    while True:
        try:
            message = input("\nYou: ").strip()
            command = message.lower()
            if message == "":
                print("Please enter a message or type help.")
            elif command == "summary" or command == "stats":
                show_summary(counts)
            elif command == "history":
                show_history(history)
            elif command == "reset":
                counts = {"positive": 0, "negative": 0, "neutral": 0}
                history = []
                print("All conversation data has been reset.")
            elif command == "help":
                show_help()
            elif command == "exit":
                save_report(counts, history)
                show_summary(counts)
                print("Mission report saved as mission_report.txt.")
                break
            elif message.startswith("/"):
                print("Unknown command. Type help to see the command list.")
            else:
                sentiment, polarity = analyze_sentiment(message)
                counts[sentiment] += 1
                history.append(
                    {"message": message, "sentiment": sentiment, "polarity": polarity})
                if sentiment == "positive":
                    print(f"{GREEN}Positive sentiment ({polarity:.2f}){RESET}")
                elif sentiment == "negative":
                    print(f"{RED}Negative sentiment ({polarity:.2f}){RESET}")
                else:
                    print(f"{YELLOW}Neutral sentiment ({polarity:.2f}){RESET}")
        except KeyboardInterrupt:
            print("\nType exit to save the mission report safely.")
        except Exception as error:
            print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()
