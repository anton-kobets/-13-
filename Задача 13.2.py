def lower_bound(items, target):
    left = 0
    right = len(items)
    while left < right:
        middle = left + (right - left) // 2
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left


def upper_bound(items, target):
    left = 0
    right = len(items)
    while left < right:
        middle = left + (right - left) // 2
        if items[middle] <= target:
            left = middle + 1
        else:
            right = middle
    return left


def count_occurrences(items, target):
    return upper_bound(items, target) - lower_bound(items, target)


assert count_occurrences([], 1) == 0
assert count_occurrences([2], 2) == 1
assert count_occurrences([1, 2, 2, 2, 3], 2) == 3
assert count_occurrences([1, 2, 2, 2, 3], 1) == 1
assert count_occurrences([1, 2, 2, 2, 3], 3) == 1
assert count_occurrences([1, 2, 2, 2, 3], 0) == 0
assert count_occurrences([1, 2, 2, 2, 3], 4) == 0
assert count_occurrences([7, 7, 7, 7], 7) == 4

numbers = sorted(int(item) for item in input("Введіть цілі числа через пробіл: ").split())
target = int(input("Введіть число для підрахунку: "))

print(f"Відсортований масив: {numbers}")
first = lower_bound(numbers, target)
last = upper_bound(numbers, target)
print(f"Перша позиція (lower_bound): {first}")
print(f"Позиція після останньої (upper_bound): {last}")
print(f"Кількість входжень числа {target}: {last - first}")