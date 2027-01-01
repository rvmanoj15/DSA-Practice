# Day 08 - Left Rotate an Array by One Position
# Difficulty: Easy
# Approach: Extra Space
# Time Complexity: O(n)
# Space Complexity: O(n)

def left_rotate(arr):
    result = arr[1:] + arr[:1]

    return result


arr = [10, 20, 30, 40, 50]

print("Original array:", arr)
print("Array after left rotation:", left_rotate(arr))
