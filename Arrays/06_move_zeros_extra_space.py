# Day 06 - Move All Zeros to the End
# Difficulty: Easy
# Approach: Extra Space
# Time Complexity: O(n)
# Space Complexity: O(n)

def move_zeros(arr):
    result = []

    for num in arr:
        if num != 0:
            result.append(num)

    zeros = len(arr) - len(result)

    for i in range(zeros):
        result.append(0)

    return result


arr = [0, 1, 0, 3, 12]

print("Original array:", arr)
print("Array after moving zeros:", move_zeros(arr))
