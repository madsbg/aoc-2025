dial_numbers = [x for x in range(100)]
zero_count = 0

with open('puzzle-input.txt', 'r') as file:
    current_position = 50
    for line in file:
        turn_string = line.strip()[1:]
        dial_turns = int(turn_string[len(turn_string) - 2:])
        if line.startswith("R"):
            new_position = current_position + dial_turns
            if new_position > 99:
                current_position = dial_numbers[(current_position - 100) + dial_turns]
            else:
                current_position = dial_numbers[current_position + dial_turns]
        elif line.startswith("L"):
            current_position = dial_numbers[current_position - dial_turns]
        else:
            print(f"Uventet input: {line}")
        if current_position == 0:
            zero_count += 1
        pass
    print(zero_count)
