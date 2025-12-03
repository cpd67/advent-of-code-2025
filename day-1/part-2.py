
def apply_dial_rotation(rotation_str: str, current_dial_num: int) -> tuple[int, int]:
    """Apply the next rotation to the current dial value to get the next dial number.
    
    Return the password value obtained from applying the rotation, based on the number
    of times we hit zero while applying the rotation.
    """
    direction = rotation_str[0]
    rotation_val = int(rotation_str[1:])
    next_dial_num = current_dial_num
    rotation_password_val = 0
    i = 1
    while i <= rotation_val:
        if direction == 'L':
            next_dial_num -= 1
        else:
            next_dial_num += 1
        if next_dial_num % 100 == 0:
            rotation_password_val += 1
        i += 1
    return rotation_password_val, next_dial_num

if __name__ == '__main__':
    current_dial = 50
    password = 0
    with open("./puzzle_input.txt", 'r') as puzzle_input:
        for line in puzzle_input:
            stripped_line = line.strip()
            if stripped_line:
                rotation_password_val, current_dial = apply_dial_rotation(stripped_line, current_dial)
                password += rotation_password_val
    print(f"The password is: {password}")
