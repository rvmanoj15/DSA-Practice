# Day 06 - Move All Zeros to the End
# Difficulty: Easy
# Approach: Two Pointers
# Time Complexity: O(n)
# Space Complexity: O(1)

def move_zeros(arr):
    position = 0

    for num in arr:
        if num != 0:
            arr[position] = num
            position += 1

    while position < len(arr):
        arr[position] = 0
        position += 1

    return arr


arr = [0, 1, 0, 3, 12]

print("Original array:", arr)
print("Array after moving zeros:", move_zeros(arr))

# Test Cases

test_cases = [
    ([0, 0, 1, 2], [1, 2, 0, 0]),
    ([1, 2, 3], [1, 2, 3]),
    ([0, 0, 0], [0, 0, 0]),
    ([0], [0]),
    ([], [])
]

for input_arr, expected in test_cases:
    result = move_zeros(input_arr.copy())
    assert result == expected

print("All test cases passed!")
