HISTORY_FILE = "history.txt"

def show_history():
  file = open(HISTORY_FILE, 'r')
  lines = file.readlines()
  if len(lines) == 0:
    print("No history found!")
  else:
    for line in reversed(lines):
      print(line.strip())
  file.close()

def clear_history():
  file = open(HISTORY_FILE, 'w') # 'w' mode will allow writing while empyting the previous content
  file.close()
  print("History cleared.")

def save_to_history(equation, result):
  #jo b user equation likhy ga usy txt file mei store kry gy, like 3+4 = 7, eq + "=" + result
  file = open(HISTORY_FILE, 'a')
  file.write(equation + "=" + str(result) + "\n")
  file.close()

def calculate(user_input):
  parts=user_input.split()
  if len(parts) != 3:
    print("Invalid Input. Use proper format: number operator number (e.g: 4 + 5)")
    return
  
  num1 = float(parts[0])
  op = parts[1]
  num2 = float(parts[2])

  if op=="+":
    result = num1 + num2
  elif op=="-":
    result = num1 - num2
  elif op=="*":
    result = num1 * num2
  elif op=="/":
    if num2 == 0:
      print("Cannot divide by zero")
      return
    result = num1 / num2
  else:
    print("Invalid operator, use only + - * /")
  if int(result) == result:
    result = int(result)
  print("Result: ", result)
  save_to_history(user_input, result)

def main():
  print("___SIMPLE CALCULATOR (type history, clear or exit)")
  while True:
    user_input = input("Enter calculation (+ - * /) or command (history, clear or exit)")
    if user_input == "exit":    # use lower()
      print("Goodbye")
      break
    elif user_input == "history":
      show_history()
    elif user_input == "clear":
      clear_history()
    else:
      calculate(user_input)

main()