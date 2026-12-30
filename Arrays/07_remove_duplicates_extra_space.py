# Day 07 - Remove Duplicates from a Sorted Array
# Difficulty: Easy
# Approach: Extra Space
# Time Complexity: O(n)
# Space Complexity: O(n)

def remove_duplicates(arr):
    result = []

    for num in arr:
        if not result or num != result[-1]:
            result.append(num)

    return result


arr = [1, 1, 2, 2, 3, 4, 4, 5]

print("Original array:", arr)
print("Array after removing duplicates:", remove_duplicates(arr))
