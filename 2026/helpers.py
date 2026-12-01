import math

def  find_top_n_frequent_lines(file_path, n=3):
    counted_input = {}
    top_n = []

    with open(file_path, "r") as input_text:
        for x in input_text:
            if x in counted_input:
                counted_input[x] += 1
            else:
                counted_input[x] = 1

    for key, value in counted_input.items():
        if len(top_n) < n:
            top_n.append((key.replace('\n', ''), value))
        else:
            min_value = min(top_n, key=lambda x: x[1])
            if value > min_value[1]:
                top_n.remove(min_value)
                top_n.append((key.replace('\n', ''), value))

    return top_n
