dial_numbers = [x for x in range(100)]
zero_count = 0

with open('puzzle-input.txt', 'r') as file:
    current_position = 50
    for line in file:
        total_turns = int(line.strip()[1:])
        zero_count += total_turns // 100
        dial_turns = total_turns % 100
        previous_position = current_position
        if line.startswith("R"):
            new_position = (current_position + dial_turns) % 100
            if 0 < new_position < current_position:
                zero_count += 1
            current_position = new_position
        elif line.startswith("L"):
            offset = current_position - dial_turns
            new_position = dial_numbers[offset]
            if new_position > current_position > 0:
                zero_count += 1
            current_position = new_position
        else:
            print(f"Uventet input: {line}")
        if current_position == 0:
            zero_count += 1
        print(f"Previous position: {previous_position} | Code: {line.strip()} | New position {new_position} | Zero pass: {zero_count}")
        pass
    print(zero_count)
