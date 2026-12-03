def sanitize_input_return_array(file_path):
    with open(file_path, "r") as file:
        input_text = file.read()

    return list(map(int, input_text.splitlines()))

def turn_input_into_array(file_path):
    with open(file_path, "r") as file:
        input_text = file.read()

    return list(input_text)

def return_input_from_file_path(file_path):
    with open(file_path, "r") as file:
        input_text = file.read()

    return input_text


def  find_top_n_frequent_lines(file_path, n=3):
    counted_input = {}
    top_n = []
    input_text = sanitize_input_return_array(file_path)

    for x in input_text:
        if x in counted_input:
            counted_input[x] += 1
        else:
            counted_input[x] = 1

    for key, value in counted_input.items():
        if len(top_n) < n:
            top_n.append((key, value))
        else:
            min_value = min(top_n, key=lambda x: x[1])
            if value > min_value[1]:
                top_n.remove(min_value)
                top_n.append((key, value))

    return top_n

def find_bottom_n_frequent_lines(file_path, n=3):
    counted_input = {}
    bottom_n = []
    input_text = sanitize_input_return_array(file_path)

    for x in input_text:
        if x in counted_input:
            counted_input[x] += 1
        else:
            counted_input[x] = 1

    for key, value in counted_input.items():
        if len(bottom_n) < n:
            bottom_n.append((key, value))
        else:
            max_value = max(bottom_n, key=lambda x: x[1])
            if value < max_value[1]:
                bottom_n.remove(max_value)
                bottom_n.append((key, value))

    return bottom_n