invalid_id_sum = 0

with open('puzzle-input.txt', 'r') as file:
    for line in file:
        id_ranges = line.strip().strip(",").split(",")
        pass
        for id_range in id_ranges:
            if not id_range.replace("-", "").isnumeric():
                continue
            id_range_begin = id_range.split("-")[0]
            id_range_end = id_range.split("-")[1]
            print(f"ID range size: {int(id_range_end) - int(id_range_begin)}")
            for range_id in range(int(id_range_begin), int(id_range_end) + 1):
                half_id_len = int(len(str(range_id))/2)
                if str(range_id)[:half_id_len] == str(range_id)[half_id_len:]:
                    print(range_id)
                    invalid_id_sum += range_id
                    pass
            pass
    print(invalid_id_sum)
