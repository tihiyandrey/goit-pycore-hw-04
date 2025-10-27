def parse_input(user_input: str):
  parts = user_input.strip().split()
  if not parts:
    return "", []
  cmd, *args = parts
  return cmd.lower(), *args

def hello_handler(args, contacts):
  return "How can I help you?"

def add_contact(args, contacts: dict):
  if len(args) != 2:
    return "Usage: add <name> <phone>"
  name, phone = args
  contacts[name] = phone
  return "Contact added."

def change_contact(args, contacts: dict):
  if len(args) != 2:
    return "Usage: change <name> <new_phone>"
  name, new_phone = args
  if name not in contacts:
    return "Contact not found."
  contacts[name] = new_phone
  return "Contact updated."

def show_phone(args, contacts: dict):
  if len(args) != 1:
    return "Usage: phone <name>"
  name = args[0]
  return contacts.get(name, "Contact not found.")

def show_all(args, contacts: dict):
  if not contacts:
    return "No contacts saved."
  return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main():
  contacts = {}
  print("Welcome to the assistant bot!")

  while True:
    user_input = input("Enter a command: ")
    command, *args = parse_input(user_input)

    if command in ("close", "exit"):
      print("Good bye!")
      break

    if command == "hello":
      print(hello_handler(args, contacts))
    elif command == "add":
      print(add_contact(args, contacts))
    elif command == "change":
      print(change_contact(args, contacts))
    elif command == "phone":
      print(show_phone(args, contacts))
    elif command == "all":
      print(show_all(args, contacts))
    else:
      print("Invalid command.")


if __name__ == "__main__":
  main()