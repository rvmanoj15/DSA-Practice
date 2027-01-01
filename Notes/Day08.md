# Day 08 - Left Rotate an Array by One Position

## Problem
Left rotate an array by one position.
Move the first element to the last position.

## Example

Input:
[10, 20, 30, 40, 50]

Output:
[20, 30, 40, 50, 10]

## Approach 1: Temporary Variable

- Store the first element in a variable.
- Shift remaining elements one position left.
- Place the first element at the last position.

Time Complexity: O(n)
Space Complexity: O(1)

## Approach 2: Extra Space

- Use Python slicing to create a new array.
- Move the first element to the end.
- Return the new array.

Time Complexity: O(n)
Space Complexity: O(n)

## Key Learning

- Array Rotation
- Array Traversal
- Temporary Variables
- Python Slicing
- In-place Modification

## Test Cases

1. [10, 20, 30, 40] -> [20, 30, 40, 10]
2. [1, 2] -> [2, 1]
3. [5] -> [5]
4. [] -> []
5. [0, 0, 0] -> [0, 0, 0]

Status: Completed
