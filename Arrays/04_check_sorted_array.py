# Day 04 - Check if Array is Sorted
# Difficulty: Easy
# Approach: Single Traversal
# Time Complexity: O(n)
# Space Complexity: O(1)

def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True


arr = [10, 20, 30, 40, 50]

print("Original array:", arr)

if is_sorted(arr):
    print("Array is sorted")
else:
    print("Array is not sorted")
