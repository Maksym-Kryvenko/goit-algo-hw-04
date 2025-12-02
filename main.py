import timeit
import random

from sort_algorythms import merge_sort, insertion_sort, tim_sort

# Set seed for reproducibility
random.seed(42)

test_arrays = [
    # Small arrays
    ("Small random (10)", random.sample(range(100), 10)),
    ("Small sorted (10)", list(range(10))),
    ("Small reversed (10)", list(range(10, 0, -1))),
    # Medium arrays
    ("Medium random (100)", random.sample(range(1000), 100)),
    ("Medium sorted (100)", list(range(100))),
    ("Medium reversed (100)", list(range(100, 0, -1))),
    ("Medium duplicates (100)", [random.randint(0, 10) for _ in range(100)]),
    # Large arrays
    ("Large random (1000)", random.sample(range(10000), 1000)),
    ("Large sorted (1000)", list(range(1000))),
    ("Large reversed (1000)", list(range(1000, 0, -1))),
    ("Large duplicates (1000)", [random.randint(0, 100) for _ in range(1000)]),
    # Very large arrays
    ("Very large random (5000)", random.sample(range(50000), 5000)),
    ("Very large sorted (5000)", list(range(5000))),
    ("Very large reversed (5000)", list(range(5000, 0, -1))),
    # Edge cases
    ("Empty", []),
    ("Single element", [42]),
    ("Two elements", [2, 1]),
]

if __name__ == "__main__":
    print("=" * 80)
    print("SORTING ALGORITHM PERFORMANCE COMPARISON")
    print("=" * 80)
    print()
    insertion_total = 0
    merge_total = 0
    tim_total = 0

    for name, arr in test_arrays:
        print(f"Test: {name}")
        print(f"Array size: {len(arr)}")

        # Run tests with multiple iterations for better accuracy on small arrays
        iterations = 100 if len(arr) < 100 else 10 if len(arr) < 1000 else 1

        insertion_time = (
            timeit.timeit(lambda: insertion_sort(arr.copy()), number=iterations)
            / iterations
        )
        merge_time = (
            timeit.timeit(lambda: merge_sort(arr.copy()), number=iterations)
            / iterations
        )
        tim_time = (
            timeit.timeit(lambda: tim_sort(arr.copy()), number=iterations) / iterations
        )

        insertion_total += insertion_time
        merge_total += merge_time
        tim_total += tim_time

        print(f"\tInsertion Sort: {insertion_time:.6f}s")
        print(f"\tMerge Sort:     {merge_time:.6f}s")
        print(f"\tTim Sort:       {tim_time:.6f}s")

        # Find the fastest
        times = [
            ("Insertion", insertion_time),
            ("Merge", merge_time),
            ("Tim", tim_time),
        ]
        fastest = min(times, key=lambda x: x[1])
        print(f"\t✓ Fastest: {fastest[0]} Sort")
        print()

    print("*" * 80)
    print(
        f"Average execution time:\n"
        f"      - Insertion Sort: {insertion_total / len(test_arrays):.6f}s\n"
        f"      - Merge Sort:     {merge_total / len(test_arrays):.6f}s\n"
        f"      - Tim Sort:       {tim_total / len(test_arrays):.6f}s"
    )

    print("=" * 80)
