# Day1.py
#
# First attempt at doing Day 1 of Advent of Code 2025

import time
import numpy as np
import operator
from functools import reduce

from pip._internal.models import candidate


def read_input(file_name):
    with open(file_name, 'r') as f:
        read_list = f.read().splitlines()

    final_counter = dict()

    for number in read_list:
        if int(number) not in final_counter:
            final_counter[int(number)] = 1
        else:
            final_counter[int(number)] += 1

    return final_counter


def return_max(input_list):
    max_cal = np.max(input_list)
    where = np.where(input_list == max_cal)[0][0]

    return [int(max_cal), where]


def return_top3(input_list):
    sorted_list = dict(sorted(input_list.items(), key=lambda x: x[1], reverse=True))
    candidates = list(sorted_list.keys())[0:3]
    candidates_vals = list(sorted_list.values())[0:3]
    cal_sum = reduce(operator.mul, candidates)
    #where_three = np.where(input_list > sorted_list.values()[3])[0]

    return [int(cal_sum), candidates, candidates_vals]

def return_bottom3(input_list):
    sorted_list = dict(sorted(input_list.items(), key=lambda x: x[1]))
    candidates = list(sorted_list.keys())[0:3]
    candidates_vals = list(sorted_list.values())[0:3]
    cal_sum = reduce(operator.mul, candidates)
    #where_three = np.where(input_list > sorted_list.values()[3])[0]

    return [int(cal_sum), candidates, candidates_vals]


def main():
    ## Part 1
    # a = read_input("Day1_test_input.txt")
    a = read_input("Day1_input.txt")
    answer = return_top3(a)
    print(f'Values {answer[1]} appear {answer[2]} times give {answer[0]} as the product.')


def main2():
    # Part 2
    # b = read_input("Day1_test_input.txt")
    b = read_input("Day1_input.txt")
    answer2 = return_bottom3(b)
    print(f'Values {answer2[1]} appear {answer2[2]} times give {answer2[0]} as the product.')


if __name__ == "__main__":
    ## Part 1
    startTime = time.perf_counter()
    main()
    print(f'{time.perf_counter() - startTime} sec.')

    ## Part 2
    startTime = time.perf_counter()
    main2()
    print(f'{time.perf_counter() - startTime} sec.')
