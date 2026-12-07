def binary_search(items, target):
    left = 0
    right = len(items) - 1
    while left <= right:
        middle = left + (right - left) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


assert binary_search([], 1) == -1
assert binary_search([5], 5) == 0
assert binary_search([5], 3) == -1
assert binary_search([1, 3, 5, 7, 9], 1) == 0
assert binary_search([1, 3, 5, 7, 9], 9) == 4
assert binary_search([1, 3, 5, 7, 9], 7) == 3
assert binary_search([1, 3, 5, 7, 9], 4) == -1
assert binary_search([1, 3, 5, 7, 9], 10) == -1

numbers = sorted(int(item) for item in input("Введіть цілі числа через пробіл: ").split())
target = int(input("Введіть число для пошуку: "))

print(f"Відсортований масив: {numbers}")
index = binary_search(numbers, target)

if index == -1:
    print(f"Число {target} не знайдено")
else:
    print(f"Число {target} знайдено за індексом {index}")