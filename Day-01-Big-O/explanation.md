# Day 01 Explanation: Concatenation of Array

## Problem

LeetCode 1929: Concatenation of Array

Given an array `nums`, create a new array that contains `nums` twice.

Example:

```text
nums = [1, 2, 1]
answer = [1, 2, 1, 1, 2, 1]
```

## Thought Process

The problem asks us to build an array of size `2n`.

If the original array is:

```text
[1, 2, 1]
```

Then the result should be:

```text
[1, 2, 1] + [1, 2, 1]
```

So we can simply concatenate the array with itself.

## Step-by-Step Dry Run

Input:

```text
nums = [1, 3, 2, 1]
```

Operation:

```text
nums + nums
```

Result:

```text
[1, 3, 2, 1, 1, 3, 2, 1]
```

## Flowchart

```mermaid
flowchart TD
    A["Receive nums"] --> B["Make first copy of nums"]
    B --> C["Make second copy of nums"]
    C --> D["Join both copies"]
    D --> E["Return joined array"]
```

## Complexity

Time complexity: `O(n)`

Why: The algorithm must copy `n` elements twice into a new array. That is `2n` work, and constants are ignored, so it becomes `O(n)`.

Space complexity: `O(n)`

Why: The output array size grows with the input size. If `nums` has `n` elements, the answer has `2n` elements, which is still `O(n)`.

## Edge Cases

- If `nums` has one element, return that element twice.
- If all values are the same, still repeat the same array.
- If values are negative, the logic does not change.

## What I Learned

- Array concatenation creates a new array.
- Even simple-looking operations can still have time and space complexity.
- `O(2n)` is written as `O(n)` because constants are ignored.

