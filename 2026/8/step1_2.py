import sys
from functools import cache

seed, start, length = sys.stdin.readlines()
seed = seed.strip().split(" ")[-1]
start = int(start.strip().split(" ")[-1])
length = int(length.strip().split(" ")[-1])


def lazy(seed, start, length):

    step = 1
    while len(seed) < start + length:
        sub = seed[step - 1 : step + step - 1]
        sub = sub[::-1]
        seed += sub
        step += 1

    return seed[start - 1 : start + length - 1]


@cache
def get_step(pos):
    first = 0
    step = 1
    while first + step <= pos:
        first += step
        step += 1

    return (first, step)


def get_pos(seed_len, pos):
    while pos >= seed_len:
        second_part = pos - seed_len
        first, step = get_step(second_part)
        offset = second_part - first
        pos = step - 1 + (step - 1) - offset
    return pos


def clever(seed, start, length):
    start -= 1
    seed_len = len(seed)
    pw = [seed[get_pos(seed_len, x)] for x in range(start, start + length)]
    return "".join(pw)


print("Step 1:", lazy(seed, start, length))
start += 100000000000000
print("Step 2:", clever(seed, start, length))
