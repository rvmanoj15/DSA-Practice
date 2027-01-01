# Day 08 - Left Rotate an Array by One Position
# Difficulty: Easy
# Approach: Temporary Variable
# Time Complexity: O(n)
# Space Complexity: O(1)

def left_rotate(arr):
    if len(arr) <= 1:
        return arr

    first = arr[0]

    for i in range(len(arr) - 1):
        arr[i] = arr[i + 1]

    arr[-1] = first

    return arr


arr = [10, 20, 30, 40, 50]

print("Original array:", arr)
print("Array after left rotation:", left_rotate(arr))

# Test Cases

test_cases = [
    ([10, 20, 30, 40], [20, 30, 40, 10]),
    ([1, 2], [2, 1]),
    ([5], [5]),
    ([], []),
    ([0, 0, 0], [0, 0, 0])
]

for input_arr, expected in test_cases:
    arr_copy = input_arr.copy()
    result = left_rotate(arr_copy)

    assert result == expected

print("All test cases passed!")
