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





PASS_MARK = 10  # minimum average (out of 20) to pass


def check_pass(average):
    """Return True if the student passes, False otherwise."""
    return average >= PASS_MARK


def get_mention(average):
    """Return the mention that matches the average."""
    if average >= 16:
        return "Very good"
    elif average >= 14:
        return "Good"
    elif average >= 12:
        return "Fairly good"
    elif average >= 10:
        return "Pass"
    else:
        return "Fail"


def show_result(average):
    """Display the average, the mention and whether the student passes."""
    print("Average:", round(average, 2), "/ 20")
    print("Mention:", get_mention(average))
    if check_pass(average):
        print("Result: the student PASSES.")
    else:
        print("Result: the student FAILS.")

    
def main():
    print("STUDENT GRADE CALCULATOR")
    
    n = ask_number(1, 20)
    
    average = compute_average(n)
    
    print("\n--- FINAL RESULT ---")
    show_result(average)


main()

       
