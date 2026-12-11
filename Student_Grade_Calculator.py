def ask_number(low, high):
    """Ask until the user enters a whole number between low and high."""
    text = input(f"Enter a number between {low} and {high}: ").strip()
    while not text.isdigit() or int(text) < low or int(text) > high:
        text = input("Invalid. Try again: ").strip()
    return int(text)



def compute_average(n):
    """Ask for n marks (out of 20) and return their average."""
    total = 0
    for i in range(1, n + 1):
        print("Mark of subject", i)
        total = total + ask_number(0, 20)
    return total / n
