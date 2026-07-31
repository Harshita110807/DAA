import random
import time
import sys

sys.setrecursionlimit(20000)

count = 0


def split(array, left, right):
    global count

    pivot_value = array[right]
    boundary = left - 1

    for index in range(left, right):
        count += 1
        if array[index] <= pivot_value:
            boundary += 1
            array[boundary], array[index] = array[index], array[boundary]

    array[boundary + 1], array[right] = array[right], array[boundary + 1]
    return boundary + 1


def quicksort_fixed(array, left, right):
    if left >= right:
        return

    pivot = split(array, left, right)

    quicksort_fixed(array, left, pivot - 1)
    quicksort_fixed(array, pivot + 1, right)


def quicksort_random(array, left, right):
    if left >= right:
        return

    random_pivot = random.randrange(left, right + 1)
    array[random_pivot], array[right] = array[right], array[random_pivot]

    pivot = split(array, left, right)

    quicksort_random(array, left, pivot - 1)
    quicksort_random(array, pivot + 1, right)


def evaluate(sorting_method, values):
    global count

    temp = values.copy()
    count = 0

    start_time = time.perf_counter()
    sorting_method(temp, 0, len(temp) - 1)
    finish_time = time.perf_counter()

    return count, (finish_time - start_time) * 1000


SIZE = 5000

datasets = {}

datasets["Random"] = [random.randint(1, 100000) for _ in range(SIZE)]

datasets["Ascending"] = [i for i in range(SIZE)]

datasets["Descending"] = [i for i in range(SIZE, 0, -1)]

almost_sorted = [i for i in range(SIZE)]

for _ in range(SIZE // 20):
    x = random.randint(0, SIZE - 1)
    y = random.randint(0, SIZE - 1)
    almost_sorted[x], almost_sorted[y] = almost_sorted[y], almost_sorted[x]

datasets["Nearly Sorted"] = almost_sorted

print("=" * 82)
print("{:<18}{:>15}{:>15}{:>15}{:>15}".format(
    "Dataset",
    "DQS Comp",
    "DQS(ms)",
    "RQS Comp",
    "RQS(ms)"
))
print("=" * 82)

for name, values in datasets.items():

    d_comp, d_time = evaluate(quicksort_fixed, values)
    r_comp, r_time = evaluate(quicksort_random, values)

    print("{:<18}{:>15}{:>15.2f}{:>15}{:>15.2f}".format(
        name,
        d_comp,
        d_time,
        r_comp,
        r_time
    ))
