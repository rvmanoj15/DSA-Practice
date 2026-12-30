# Day 07 - Remove Duplicates from a Sorted Array
# Difficulty: Easy
# Approach: Two Pointers
# Time Complexity: O(n)
# Space Complexity: O(1)

def remove_duplicates(arr):
    if len(arr) == 0:
        return 0

    position = 1

    for i in range(1, len(arr)):
        if arr[i] != arr[position - 1]:
            arr[position] = arr[i]
            position += 1

    return position


arr = [1, 1, 2, 2, 3, 4, 4, 5]

print("Original array:", arr)

count = remove_duplicates(arr)

print("Array after removing duplicates:", arr[:count])
