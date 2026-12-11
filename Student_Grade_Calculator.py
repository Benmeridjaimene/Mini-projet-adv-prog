def ask_number(low, high, label="a number"):
    """Ask until the user enters a whole number between low and high."""
    text = input(f"Enter {label} between {low} and {high}: ").strip()
    while not text.isdigit() or int(text) < low or int(text) > high:
        text = input("Invalid. Try again: ").strip()
    return int(text)

def ask_mark(low, high, label="the mark"):
    """Ask until the user enters a number (decimals allowed) between low and high."""
    text = input(f"Enter {label} between {low} and {high}: ").strip().replace(",", ".")
    while True:
        try:
            value = float(text)
            if low <= value <= high:
                return value
        except ValueError:
            pass
        text = input("Invalid. Try again: ").strip().replace(",", ".")

def compute_average(n):
    """Ask for n marks (out of 20) and return their average."""
    total = 0
    for i in range(1, n + 1):
        print("Mark of subject", i)
        total = total + ask_number(0, 20)
    return total / n



def compute_weighted_average(n):
    """Ask for n marks (out of 20) with their coefficients
    and return the weighted average."""
    total = 0
    total_coeff = 0
    for i in range(1, n + 1):
        print("\nSubject", i)
        mark = ask_mark(0, 20, "the mark")
        coeff = ask_number(1, 10, "the coefficient")
        total = total + mark * coeff
        total_coeff = total_coeff + coeff
    return total / total_coeff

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
    
    n = ask_number(1, 20,"the number of subjects")
    
    average = compute_weighted_average(n)
    
    print("\n--- FINAL RESULT ---")
    show_result(average)


main()

       
