# Day 05 - Find the Second Largest Element using python
# Difficulty: Easy
# Approach: Single Traversal
# Time Complexity: O(n)
# Space Complexity: O(1)

def second_largest(arr):
    largest = None
    second = None

    for num in arr:
        if largest is None or num > largest:
            second = largest
            largest = num

        elif num != largest and (second is None or num > second):
            second = num

    return second


arr = [10, 20, 30, 40, 50]

print("Original array:", arr)
print("Second largest element:", second_largest(arr))
