f = open("input.txt", "r")

spelled_out_numbers = set(["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"])

def get_num_str_size(num: int) -> int:
    ret = 0
    if num in [1, 2, 6]:
        ret = 3
    elif num in [3, 7, 8]:
        ret = 5
    elif num in [4, 5, 9]:
        ret = 4
    return ret

def line_cut(line: str, num: int, index: int) -> str:
    cut_size = get_num_str_size(num)
    line_size = len(line)
    return line[:index+1] + " "*(cut_size-1) + line[index+cut_size-1:]

def match_num(line: str, result: dict, line_no: int) -> str:
    ret = -1
    pos = 1
    index = 0
    for i in spelled_out_numbers:
        index = line.find(i)
        if index != -1:
            result[line_no, index] = pos
            line = line_cut(line, pos, index)
            ret = pos
        pos += 1
    return line

def find_first_last_digits(line: str) -> tuple:
    digits = []
    for i in range(len(line)):
        if line[i].isdigit():
            digits.append((i, int(line[i])))
        elif line[i:i+5] in spelled_out_numbers:
            digits.append((i, int(spelled_out_numbers.index(line[i:i+5]) + 1)))
    return digits[0][1], digits[-1][1]

result = {}
line_no = 0

for line in f.readlines():
    first_digit, last_digit = find_first_last_digits(line)
    result[line_no] = first_digit * 10 + last_digit
    line_no += 1

sum = 0
for value in result.values():
    sum += value

print(sum)
