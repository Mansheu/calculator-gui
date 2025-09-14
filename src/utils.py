def is_valid_number(input_string):
    """Check if the input string is a valid number."""
    try:
        float(input_string)
        return True
    except ValueError:
        return False

def format_result(result):
    """Format the result to a string with a maximum of two decimal places."""
    if isinstance(result, float):
        return f"{result:.2f}"
    return str(result)