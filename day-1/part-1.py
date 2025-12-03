
def apply_dial_rotation(rotation_str: str, current_dial_num: int) -> int:
    """Apply the next rotation to the current dial value to get the next dial number."""
    direction = rotation_str[0]
    rotation_val = int(rotation_str[1:])
    next_dial_num = current_dial_num
    if direction == 'L':
        next_dial_num -= rotation_val
    else:
        next_dial_num += rotation_val
    return next_dial_num % 100


if __name__ == '__main__':
    current_dial_num = 50
    password = 0
    with open("./puzzle_input.txt", 'r') as puzzle_input:
        for rotation_line in puzzle_input:
            stripped_line = rotation_line.strip()
            if stripped_line:
                current_dial_num = apply_dial_rotation(stripped_line, current_dial_num)
                if current_dial_num == 0:
                    password += 1
    print(f"The password is: {password}")
