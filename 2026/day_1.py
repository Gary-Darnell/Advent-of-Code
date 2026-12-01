import math
input_text = open("inputs.txt", "r")

counted_input = {}
top_3 = []
for x in input_text:
    if x in counted_input:
        counted_input[x] += 1
    else:
        counted_input[x] = 1

for key, value in counted_input.items():
    if len(top_3) < 3:
            top_3.append((key.replace('\n', ''), value))
    else:
        min_value = min(top_3, key=lambda x: x[1])
        if value > min_value[1]:
            top_3.remove(min_value)
            top_3.append((key.replace('\n', ''), value))

ids = []
for x in top_3:
    print(f"Line: {x[0]}, Count: {x[1]}")
    ids.append(int(x[0]))

result = math.prod(ids)

print("Top 3 most frequent lines:", top_3)
print("Product of the top 3 IDs:", result)