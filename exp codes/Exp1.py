import random
import time


def interpolation_search(arr, key):
    left = 0
    right = len(arr) - 1
    count = 0

    while left <= right and left < len(arr) and right >= 0:
        if key < arr[left] or key > arr[right]:
            break

        count += 1

        if arr[left] == arr[right]:
            if arr[left] == key:
                return left, count
            break

        position = left + ((key - arr[left]) * (right - left)) // (arr[right] - arr[left])

        if position < left or position > right:
            break

        if arr[position] == key:
            return position, count
        elif arr[position] < key:
            left = position + 1
        else:
            right = position - 1

    return -1, count


def binary_search(arr, key):
    start = 0
    end = len(arr) - 1
    count = 0

    while start <= end:
        count += 1
        middle = (start + end) // 2

        if arr[middle] == key:
            return middle, count
        elif arr[middle] < key:
            start = middle + 1
        else:
            end = middle - 1

    return -1, count


def compare_performance():
    test_sizes = [1000, 5000, 10000, 50000, 100000]

    print("{:<10}{:<15}{:<15}{:<18}{:<18}".format(
        "Size", "IS Time(ms)", "BS Time(ms)",
        "IS Comparisons", "BS Comparisons"))
    print("-" * 76)

    for n in test_sizes:
        data = sorted(random.sample(range(n * 20), n))
        key = random.choice(data)

        start = time.perf_counter()
        for _ in range(100):
            _, is_comp = interpolation_search(data, key)
        is_time = ((time.perf_counter() - start) / 100) * 1000

        start = time.perf_counter()
        for _ in range(100):
            _, bs_comp = binary_search(data, key)
        bs_time = ((time.perf_counter() - start) / 100) * 1000

        print("{:<10}{:<15.5f}{:<15.5f}{:<18}{:<18}".format(
            n, is_time, bs_time, is_comp, bs_comp))


def main():
    numbers = [3, 8, 12, 19, 25, 34, 41, 57, 68, 79, 91, 105]
    search_key = 57

    index, comparisons = interpolation_search(numbers, search_key)

    print("Array:", numbers)
    print("Element to Search:", search_key)

    if index != -1:
        print("Element found at index:", index)
    else:
        print("Element not found.")

    print("Number of Comparisons:", comparisons)
    print()

    compare_performance()


if __name__ == "__main__":
    main()
    