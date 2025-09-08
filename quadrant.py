# Global list to represent the stack for daisy counts
# This list will hold integer values, adhering to the LIFO principle.
daisy_counts_stack = []

def is_empty():
    """
    Checks if the daisy count stack is currently empty.
    Returns True if the stack has no elements, False otherwise.
    """
    return len(daisy_counts_stack) == 0

def push_daisy_count(count):
    """
    Pushes the number of daisies found in a quadrat onto the stack.
    This operation adds an element to the end of the list, simulating the top of the stack.
    Input validation ensures only non-negative whole numbers are added.
    """
    if isinstance(count, int) and count >= 0:
        daisy_counts_stack.append(count) # append() adds to the end, simulating a push [5]
        print(f"Pushed {count} daisies onto the stack.")
    else:
        print("Invalid input: Please enter a non-negative whole number for daisy count.")

def peek_last_count():
    """
    Peeks at the last recorded daisy count without removing it from the stack.
    This allows viewing the data at the top of the stack.
    """
    if is_empty():
        print("The stack is empty. No count to peek at.")
        return None
    else:
        # Access the last element in the list for peeking (top of the stack) [6]
        last_count = daisy_counts_stack[-1]
        print(f"Last recorded count (peek): {last_count} daisies.")
        return last_count

def pop_last_count():
    """
    Removes and returns the last recorded daisy count from the stack.
    This simulates undoing a mistake or processing the top element.
    """
    if is_empty():
        print("The stack is empty. No count to pop.")
        return None
    else:
        # pop() removes and returns the last item from a list [7]
        popped_count = daisy_counts_stack.pop()
        print(f"Popped {popped_count} daisies from the stack (mistake undone).")
        return popped_count

def display_all_counts_lifo():
    """
    Displays all daisy counts in the stack by repeatedly popping until empty,
    demonstrating the Last In, First Out (LIFO) principle.
    """
    if is_empty():
        print("The stack is empty. Nothing to display.")
        return

    print("\n--- Displaying all daisy counts (LIFO principle) ---")
    # Use a while loop to repeatedly pop until the stack is empty [8]
    while not is_empty():
        count = daisy_counts_stack.pop()
        print(f"Recorded count: {count} daisies.")
    print("All counts have been displayed and the stack is now empty.")

def run_daisy_counting_simulation():
    """
    Runs an interactive menu-driven simulation for counting daisies using a stack.
    Utilises print statements for debugging and user feedback [4, 9].
    """
    print("Welcome to the Daisy Counting Simulation!")

    while True:
        print("\n--- Daisy Counting Simulation Menu ---")
        print("1. Push: Add daisies from a quadrat (onto stack)")
        print("2. Peek: View the last recorded count (top of stack)")
        print("3. Pop: Remove the last recorded count (undo mistake)")
        print("4. Display All: Show all counts (empties stack - LIFO)")
        print("5. Exit: End the simulation")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            try:
                # Use a try-except block for exception handling of user input [10, 11]
                count = int(input("Enter the number of daisies found in the quadrat: "))
                push_daisy_count(count)
            except ValueError:
                print("Invalid input: Please enter a whole number.")
        elif choice == '2':
            peek_last_count()
        elif choice == '3':
            pop_last_count()
        elif choice == '4':
            display_all_counts_lifo()
        elif choice == '5':
            print("Exiting Daisy Counting Simulation. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

# This ensures the simulation runs when the script is executed
if __name__ == "__main__":
    run_daisy_counting_simulation()