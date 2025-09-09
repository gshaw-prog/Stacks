# Global list to represent the stack, adhering to the LIFO principle [1]
current_stack = []

def _draw_stack_state(operation_description=""):
    """
    Generates a textual sketch of the current state of the stack,
    demonstrating the LIFO principle visually.
    """
    print(f"\n--- Stack State After: {operation_description} ---")
    if not current_stack:
        print("--- Empty ---")
    else:
        print("--- Top ---")
        # Iterate in reverse to show the Last In, First Out order
        for item in reversed(current_stack):
            print(f"| {str(item).ljust(6)} |")
    print("-----------\n")

def push_onto_stack(item):
    """
    Pushes an item onto the top of the stack.
    This uses the list's append() method, adding to the end which simulates the top [i].
    """
    current_stack.append(item) 
    print(f"Operation: **push({item})**")
    _draw_stack_state(f"push({item})")

def peek_stack():
    """
    Peeks at the top item of the stack without removing it.
    This accesses the last element of the list, which represents the top of the stack [i].
    """
    if not current_stack:
        print("Operation: **peek()**")
        print("The stack is empty. No value to peek.")
        _draw_stack_state("peek() (empty stack)")
        return None
    
    top_item = current_stack[-1] # Accesses the last item [i]
    print(f"Operation: **peek()** (Note the value viewed: **{top_item}**)") 
    _draw_stack_state(f"peek() (viewed {top_item})")
    return top_item

def pop_from_stack():
    """
    Removes and returns the top item from the stack.
    This uses the list's pop() method, removing and returning the last item [i].
    """
    if not current_stack:
        print("Operation: **pop()**")
        print("The stack is empty. No value to pop.")
        _draw_stack_state("pop() (empty stack)")
        return None
    
    popped_item = current_stack.pop() # Removes and returns the last item [i]
    print(f"Operation: **pop()** (Note the value removed: **{popped_item}**)") 
    _draw_stack_state(f"pop() (removed {popped_item})")
    return popped_item

# --- Simulation of Example Operations ---

print("Starting Stack Simulation:\n")
_draw_stack_state("Initial State")

# 1. push(8)
push_onto_stack(8)

# 2. push(10)
push_onto_stack(10)

# 3. peek() (Note the value viewed)
peek_stack()

# 4. push(14)
push_onto_stack(14)

# 5. pop() (Note the value removed)
pop_from_stack()

# 6. pop() (Note the value removed)
pop_from_stack()

# --- Final State of the Stack ---
print("\n--- **Final State of the Stack** ---")
_draw_stack_state("Final State")
