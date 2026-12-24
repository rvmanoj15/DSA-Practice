# Day 01 - Find the Largest Element in an Array
# Difficulty: Easy
# Time Complexity: O(n)
# Space Complexity: O(1)

def find_largest(arr):
    if not arr:
        return None

    largest = arr[0]

    for num in arr:
        if num > largest:
            largest = num

    return largest


arr = [10, 25, 45, 89, 56]
print("Largest element:", find_largest(arr))
