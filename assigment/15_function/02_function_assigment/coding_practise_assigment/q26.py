def get_coordinates(x=0, y=0):
    """
    Returns the x and y coordinates. 
    Defaults to (0, 0) if no arguments are provided.
    """
    return x, y

# --- Test Cases ---

# 1. Default call (no arguments provided)
default_test = get_coordinates()
print(f"Default call: {default_test}")  # Output: (0, 0)

# 2. Call with only the 'x' keyword argument
only_x_test = get_coordinates(x=5)
print(f"Only x keyword: {only_x_test}")  # Output: (5, 0)

# 3. Call with only the 'y' keyword argument
only_y_test = get_coordinates(y=10)
print(f"Only y keyword: {only_y_test}")  # Output: (0, 10)
