from detector import analyze_message
from history import save_scan, get_history


def scan_message():

    message = input("\nEnter your message: ")

    print("\nAnalysing message...")

    result = analyze_message(message)

    save_scan(message, result)

    print("\n========== DETECTION RESULTS ==========")

    if result["detected_keywords"]:

        for item in result["detected_keywords"]:
            print(
                f"Keyword: {item['keyword']} | "
                f"Category: {item['category']} | "
                f"Weight: {item['weight']}"
            )

    else:
        print("No suspicious keywords detected.")

    print("\n========== SCAM CATEGORIES ==========")

    if result["detected_categories"]:

        for category in result["detected_categories"]:
            print(category)

    else:
        print("No suspicious categories detected.")

    print("\n========== RISK ASSESSMENT ==========")

    print("Suspicion Score:", result["score"])
    print("Risk Level:", result["risk_level"])


def view_history():

    history = get_history()

    print("\n========== SCAN HISTORY ==========")

    if not history:
        print("No previous scans found.")
        return

    for index, scan in enumerate(history, start=1):

        print(f"\nScan #{index}")
        print("Message:", scan["message"])
        print("Risk Level:", scan["risk_level"])
        print("Score:", scan["score"])
        print("Date:", scan["timestamp"])
        print("--------------------------------")


def main():

    while True:

        print("\n================================")
        print("         WELCOME TO SCAMSENSE")
        print("================================")

        print("1. Scan a message")
        print("2. View scan history")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            scan_message()

        elif choice == "2":
            view_history()

        elif choice == "3":
            print("\nThank you for using ScamSense!")
            break

        else:
            print("\nInvalid choice. Try again.")


if __name__ == "__main__":
    main()