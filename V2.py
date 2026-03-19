HISTORY_FILE = "history1.txt"


def show_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            lines = file.readlines()

        if not lines:
            print("No history found!")
        else:
            for line in reversed(lines):
                print(line.strip())

    except FileNotFoundError:
        print("No history file found yet.")


def clear_history():
    try:
        with open(HISTORY_FILE, "w"):
            pass   # file gets cleared automatically
        print("History cleared.")

    except Exception as e:
        print("Error while clearing history:", e)


def save_to_history(equation, result):
    try:
        with open(HISTORY_FILE, "a") as file:
            file.write(f"{equation} = {result}\n")

    except Exception as e:
        print("Failed to save history:", e)


def calculate(user_input):
    try:
        parts = user_input.split()

        if len(parts) != 3:
            print("Invalid format. Use: number operator number (e.g. 4 + 5)")
            return

        num1 = float(parts[0])
        op = parts[1]
        num2 = float(parts[2])

        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 == 0:
                print("Cannot divide by zero")
                return
            result = num1 / num2
        else:
            print("Invalid operator. Use + - * /")
            return

        if int(result) == result:
            result = int(result)

        print("Result:", result)
        save_to_history(user_input, result)

    except ValueError:
        print("Invalid number entered.")
    except Exception as e:
        print("Calculation error:", e)


def main():
    print("___ SIMPLE CALCULATOR ___")
    print("Commands: history | clear | exit")

    while True:
        user_input = input(">> ").lower()

        if user_input == "exit":
            print("Goodbye!")
            break
        elif user_input == "history":
            show_history()
        elif user_input == "clear":
            clear_history()
        else:
            calculate(user_input)


main()
