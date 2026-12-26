# Day 03 - Reverse an Array
# Difficulty: Easy
# Approach: Two Pointers
# Time Complexity: O(n)
# Space Complexity: O(1)

def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr


arr = [10, 20, 30, 40, 50]
print("Original array:", arr)
print("Reversed array:", reverse_array(arr))
