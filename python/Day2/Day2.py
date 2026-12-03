# Day2.py
#
# First attempt at doing Day 2 of Advent of Code 2025

import time
import numpy as np
from collections import deque


def read_input(file_name):
    with open(file_name, 'r') as f:
        read_list = f.read().splitlines()

    return read_list


def travel_forward(input_list, command):
    #count = [idx for idx, val in enumerate(input_list) if val == 'r']
    count = [0]
    it = len(input_list)
    curr_pos = [input_list[count[-1] % it]]

    for c in command:
        for idx in range(count[-1]+1, count[-1] + 7):
            if input_list[idx % it] == c:
                count.append(idx)
                curr_pos.append(input_list[idx % it])
                break

    string = ''.join(curr_pos[1:])
    assert command == string

    return [count, curr_pos]


def gen_steps(command):
    moves_priority = deque(['r', 'v', 'b', 'g', 'y', 'o'])
    priority = [6,5,4,3,2,1]

    # command_list = [i for i in command]

    # Effectively this: keys, counts = np.unique(command_list, return_counts=True)
    command_dict = dict()
    for value in command:
        if value not in command_dict:
            command_dict[value] = 1
        else:
            command_dict[value] += 1

    # Sorting command_dict based on moves_priority
    remaining = {key: int(command_dict[key]) for key in command_dict.keys() if key in command_dict}

    final_program = ''
    running_sum = 0

    while sum(remaining.values()) > 0:
        for idx, key in enumerate(moves_priority):
            try:
                if remaining[key] > 0:
                    final_program += key
                    remaining[key] -= 1
                    moves_priority.rotate(priority[idx])
                    running_sum += priority[idx]
                    break
            except KeyError:
                continue

    return final_program, running_sum


def main():
    ## Part 1
    # a = read_input("Day2_test_input.txt")
    a = read_input("Day2_input.txt")

    for idx, program in enumerate(a):
        answer = travel_forward('roygbv', program)

        if len(program) > 10:
            print(f'Elf with program {idx} ran {answer[0][-1]} steps.')
        else:
            print(f'Elf with program {program} ran {answer[0][-1]} steps.')


def main2():
    # Part 2
    # a = read_input("Day2_test_input2.txt")
    a = read_input("Day2_input.txt")

    for idx, program in enumerate(a):
        answer = gen_steps(program)

        if len(program) > 20:
            print(f'Elf with program {idx} ran {answer[1]} steps.')
        else:
            print(f'Elf with program {answer[0]} ran {answer[1]} steps.')


if __name__ == "__main__":
    ## Part 1
    startTime = time.perf_counter()
    main()
    print(f'{time.perf_counter() - startTime} sec.')

    ## Part 2
    startTime = time.perf_counter()
    main2()
    print(f'{time.perf_counter() - startTime} sec.')
