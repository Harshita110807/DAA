import random

# Global variable to count comparisons
count = 0


def find_min_max(values, start, end):
    global count

    # Only one element
    if start == end:
        return values[start], values[start]

    # Two elements
    elif end - start == 1:
        count += 1
        if values[start] <= values[end]:
            smallest = values[start]
            largest = values[end]
        else:
            smallest = values[end]
            largest = values[start]
        return smallest, largest

    # Recursive division
    middle = (start + end) // 2

    left_small, left_large = find_min_max(values, start, middle)
    right_small, right_large = find_min_max(values, middle + 1, end)

    # Merge results
    count += 1
    final_small = min(left_small, right_small)

    count += 1
    final_large = max(left_large, right_large)

    return final_small, final_large


def normal_min_max(values):
    minimum = maximum = values[0]
    comparisons = 0

    for element in values[1:]:

        comparisons += 1
        if element < minimum:
            minimum = element

        comparisons += 1
        if element > maximum:
            maximum = element

    return minimum, maximum, comparisons


# ---------------- Example ----------------

numbers = [3, 1, 7, 4, 9, 2, 8, 5, 6, 0]

count = 0
minimum, maximum = find_min_max(numbers, 0, len(numbers) - 1)

dc_count = count
_, _, normal_count = normal_min_max(numbers)

print("Array:", numbers)
print("Min:", minimum, "Max:", maximum)
print("D&C Comparisons:", dc_count)
print("Naive Comparisons:", normal_count)

# ---------------- Comparison Table ----------------

print(f'\n{"Size":>8} {"DC Comps":>12} {"Naive Comps":>14} {"Formula 3n/2-2":>16}')
print("-" * 56)

sizes = (10, 100, 1000, 10000)

for n in sizes:

    sample = [random.randint(1, 10000) for _ in range(n)]

    count = 0
    find_min_max(sample, 0, n - 1)
    divide_conquer = count

    _, _, brute_force = normal_min_max(sample)

    expected = (3 * n) // 2 - 2

    print(f'{n:>8} {divide_conquer:>12} {brute_force:>14} {expected:>16}')