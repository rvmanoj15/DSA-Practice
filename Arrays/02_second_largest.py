# Day 02 - Find the Second Largest Element
# Difficulty: Easy
# Time Complexity: O(n)
# Space Complexity: O(1)

def second_largest(arr):
    largest = second = None

    for num in arr:
        if largest is None or num > largest:
            second = largest
            largest = num
        elif num != largest:
            if second is None or num > second:
                second = num

    return second


arr = [10, 25, 45, 89, 56]
print("Second largest element:", second_largest(arr))
