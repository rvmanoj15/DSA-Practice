# Day 06 - Move All Zeros to the End

## Problem
Move all zeros to the end of an array
without changing the order of non-zero elements.

## Example

Input:
[0, 1, 0, 3, 12]

Output:
[1, 3, 12, 0, 0]

## Approach 1: Two Pointers

- Use a position variable to track the next
  available position.
- Traverse the array.
- Move every non-zero element forward.
- Fill the remaining positions with zeros.

Time Complexity: O(n)
Space Complexity: O(1)

## Approach 2: Extra Space

- Create a new empty list.
- Add all non-zero elements to the list.
- Count the zeros.
- Append zeros to the end.

Time Complexity: O(n)
Space Complexity: O(n)

## Key Learning

- Two-pointer technique
- Array traversal
- In-place modification
- Space complexity optimization
- Maintaining element order

## Test Cases

1. [0, 0, 1, 2] -> [1, 2, 0, 0]
2. [1, 2, 3] -> [1, 2, 3]
3. [0, 0, 0] -> [0, 0, 0]
4. [0] -> [0]
5. [] -> []

Status: Completed
