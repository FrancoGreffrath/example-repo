def perform_calculation():
    try:
        num1 = float(input("First number: "))
        op = input("Operation (+, -, *, /): ")
        num2 = float(input("Second number: "))

        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            if num2 == 0:
                print("Cannot divide by zero.")
                return
            result = num1 / num2
        else:
            print("Invalid operation.")
            return

        equation = f"{num1} {op} {num2} = {result}"
        print("Result:", result)

        with open("equations.txt", "a") as f:
            f.write(equation + "\n")

    except ValueError:
        print("Please enter valid numbers.")

def show_equations():
    try:
        with open("equations.txt", "r") as f:
            print("\nPrevious equations:")
            print(f.read())
    except FileNotFoundError:
        print("No equations found.")

def main():
    while True:
        choice = input("\n1: Calculate  2: Show equations  3: Exit\nChoose: ")
        if choice == '1':
            perform_calculation()
        elif choice == '2':
            show_equations()
        elif choice == '3':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()