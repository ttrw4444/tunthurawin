def convert_to_int(value):
    try:
        return int(value)
    except ValueError:
        return "Error: Invalid input, cannot convert to integer."