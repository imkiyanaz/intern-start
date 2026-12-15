import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
FAQ_FILE = BASE_DIR / "faq.json"
TICKETS_FILE = BASE_DIR / "tickets.json"


def load_json(path, default=None):
    if not path.exists():
        if default is not None:
            return default
        raise FileNotFoundError(f"{path.name} not found.")

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        raise ValueError(f"Invalid JSON in {path.name}.")


def save_json(path, data):
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def search_faq(query):
    faq = load_json(FAQ_FILE)
    query = query.strip().lower()
    results = []

    if not query:
        return results

    for item in faq:
        question = item["question"].lower()
        keywords = item["keywords"]

        if query in question or any(
            query in keyword.lower() for keyword in keywords
        ):
            results.append(item)

    return sorted(results, key=lambda item: item["id"])


def create_ticket(title, description):
    tickets = load_json(TICKETS_FILE, [])

    ticket_id = max(
        (ticket["id"] for ticket in tickets), default=0
    ) + 1

    ticket = {
        "id": ticket_id,
        "title": title.strip(),
        "description": description.strip(),
        "status": "Open"
    }

    tickets.append(ticket)
    save_json(TICKETS_FILE, tickets)

    return ticket


def get_ticket(ticket_id):
    tickets = load_json(TICKETS_FILE, [])

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    return None


def show_commands():
    print("\nAvailable commands:")
    print("help <search text>")
    print("report")
    print("status <ticket id>")
    print("commands")
    print("exit")


def get_nonempty_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty.")


def main():
    try:
        load_json(FAQ_FILE)
        load_json(TICKETS_FILE, [])

        print("Welcome to Offline Support Assistant!")
        show_commands()

        while True:
            user_input = input("\n> ").strip()

            if not user_input:
                print("Please enter a command.")
                show_commands()
                continue

            parts = user_input.split(maxsplit=1)
            command = parts[0].lower()
            argument = parts[1] if len(parts) > 1 else ""

            if command == "help":
                if not argument:
                    print("Usage: help <search text>")
                    continue

                results = search_faq(argument)

                if not results:
                    print("پاسخ مرتبط پیدا نشد؛ برای ثبت مشکل از report استفاده کنید")
                else:
                    for item in results:
                        print(f"\nFAQ #{item['id']}")
                        print(f"Q: {item['question']}")
                        print(f"A: {item['answer']}")

            elif command == "report":
                title = get_nonempty_input("Title: ")
                description = get_nonempty_input("Description: ")

                ticket = create_ticket(title, description)

                print(f"Ticket #{ticket['id']} created successfully.")

            elif command == "status":
                if not argument:
                    print("Usage: status <ticket id>")
                    continue

                try:
                    ticket_id = int(argument)
                except ValueError:
                    print("Ticket ID must be a number.")
                    continue

                ticket = get_ticket(ticket_id)

                if ticket is None:
                    print("Ticket not found.")
                else:
                    print(f"ID: {ticket['id']}")
                    print(f"Title: {ticket['title']}")
                    print(f"Description: {ticket['description']}")
                    print(f"Status: {ticket['status']}")

            elif command == "commands":
                show_commands()

            elif command == "exit":
                print("Goodbye!")
                break

            else:
                print("Unknown command.")
                show_commands()

    except (OSError, ValueError) as error:
        print(f"Error: {error}")

    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")

main()
