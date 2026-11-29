def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Length check
    if not (2 <= len(s) <= 6):
        return False

    # First two characters must be letters
    if not (s[0].isalpha() and s[1].isalpha()):
        return False

    # All characters must be alphanumeric
    if not s.isalnum():
        return False

    # Find where digits (if any) start
    digit_started = False
    for i, char in enumerate(s):
        if char.isdigit():
            # First digit cannot be 0
            if char == '0' and not digit_started:
                return False
            digit_started = True
        elif digit_started:
            # If a letter appears after a digit, it's invalid
            return False

    return True


main()
