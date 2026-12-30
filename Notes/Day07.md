# Day 07 - Remove Duplicates from a Sorted Array

## Problem
Remove duplicate elements from a sorted array
and keep only unique elements.

## Example

Input:
[1, 1, 2, 2, 3, 4, 4, 5]

Output:
[1, 2, 3, 4, 5]

## Approach 1: Two Pointers

- Use position to track the next unique element.
- Compare adjacent elements.
- If elements are different, move the element forward.
- Return the count of unique elements.

Time Complexity: O(n)
Space Complexity: O(1)

## Approach 2: Extra Space

- Create a new empty list.
- Traverse the original array.
- Add an element if it is different from
  the last element in the new list.
- Return the new list.

Time Complexity: O(n)
Space Complexity: O(n)

## Key Learning

- Two Pointer Technique
- Array Traversal
- Removing Duplicate Elements
- In-place Modification
- Edge Case Testing

## Test Cases

1. [1, 1, 2, 2, 3] -> [1, 2, 3]
2. [1, 2, 3] -> [1, 2, 3]
3. [1, 1, 1] -> [1]
4. [1] -> [1]
5. [] -> []

Status: Completed
