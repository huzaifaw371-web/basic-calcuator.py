# --- define functions for operations ---
def add(x, y): return x + y
def subtract(x, y): return x - y
def multiple(x, y): return x * y
def divide(x, y):
    return x / y if y != 0 else "error"

# --- main program loop ---
while True:
    print("/n1.add 2.sub 3.mul 4.div 5.quit")
    choice = input("enter choice (1-5): ")
    if choice == '5': break

    if choice in ('1', '2', '3', '4'):
        try:
            n1 = float(input("num1: ")); n2 = float(input("num2: "))
            if choice == '1': print(add(n1, n2))
            elif choice == '2': print(subtract(n1, n2))
            elif choice == '3': print(multiply(n1, n2))
            elif choice == '4': print(divide(n1, n2))
        except ValueError: print("invalid input")
