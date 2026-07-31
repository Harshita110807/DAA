import math


def pack_first(items, bin_capacity=1.0):
    """First Fit Bin Packing"""

    free_space = []
    allocation = []

    for value in items:

        inserted = False

        for index in range(len(free_space)):

            if free_space[index] >= value:
                allocation[index].append(value)
                free_space[index] -= value
                inserted = True
                break

        if not inserted:
            allocation.append([value])
            free_space.append(bin_capacity - value)

    return allocation


def pack_first_desc(items, bin_capacity=1.0):
    """First Fit Decreasing"""
    ordered = sorted(items, reverse=True)
    return pack_first(ordered, bin_capacity)


def pack_best_desc(items, bin_capacity=1.0):
    """Best Fit Decreasing"""

    ordered = sorted(items, reverse=True)

    free_space = []
    allocation = []

    for value in ordered:

        chosen = -1
        minimum_left = float("inf")

        for index in range(len(free_space)):

            if free_space[index] >= value:
                remaining = free_space[index] - value

                if remaining < minimum_left:
                    minimum_left = remaining
                    chosen = index

        if chosen != -1:
            allocation[chosen].append(value)
            free_space[chosen] -= value
        else:
            allocation.append([value])
            free_space.append(bin_capacity - value)

    return allocation


def print_result(title, allocation):

    print("\n" + "=" * 45)
    print(title)
    print("=" * 45)

    for number, current_bin in enumerate(allocation, start=1):

        occupied = sum(current_bin)
        remaining = 1.0 - occupied

        graph = "█" * int(occupied * 20)

        print(f"Bin {number}")
        print(f" Items     : {current_bin}")
        print(f" Used      : {occupied:.2f}")
        print(f" Remaining : {remaining:.2f}")
        print(f" Fill      : [{graph:<20}]")
        print("-" * 45)

    print(f"Total Bins Used : {len(allocation)}")


# ---------------- Driver Program ----------------

objects = [0.5, 0.7, 0.3, 0.9, 0.2, 0.6, 0.8, 0.4, 0.1, 0.5]
capacity = 1.0

minimum_bins = math.ceil(sum(objects) / capacity)

print("\nBIN PACKING PROBLEM")
print("=" * 45)
print("Object Sizes :", objects)
print("Bin Capacity :", capacity)
print("Total Weight :", round(sum(objects), 2))
print("Minimum Possible Bins :", minimum_bins)

ff = pack_first(objects, capacity)
ffd = pack_first_desc(objects, capacity)
bfd = pack_best_desc(objects, capacity)

print_result("FIRST FIT", ff)
print_result("FIRST FIT DECREASING", ffd)
print_result("BEST FIT DECREASING", bfd)

print("\n" + "=" * 45)
print("COMPARISON")
print("=" * 45)
print(f"Lower Bound           : {minimum_bins}")
print(f"First Fit             : {len(ff)} bins")
print(f"First Fit Decreasing  : {len(ffd)} bins")
print(f"Best Fit Decreasing   : {len(bfd)} bins")
print("=" * 45)
