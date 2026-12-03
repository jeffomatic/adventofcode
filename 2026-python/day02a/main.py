import util

COLOR_INDEX = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}
PERIOD = 6  # len(COLOR_INDEX)

program = list(util.input_str())
cur_cycle = 0
cur_index = 0

for c in program:
    next_index = COLOR_INDEX[c]
    if next_index <= cur_index:
        cur_cycle += 1
    cur_index = next_index

print(PERIOD * cur_cycle + cur_index)
