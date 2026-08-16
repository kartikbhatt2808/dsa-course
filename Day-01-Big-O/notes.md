# Day 01: Big O Notation

## Goal

Today we learn how to measure the efficiency of code using Big O notation. Big O helps us answer a simple question:

> How does the running time or memory usage grow when the input size grows?

This is one of the most important foundations for DSA because almost every interview problem is not only about getting the correct answer, but also about getting it efficiently.

## What Is Big O?

Big O notation describes the upper bound of an algorithm's growth.

If `n` is the input size:

- `O(1)` means the work stays constant.
- `O(n)` means the work grows linearly with input.
- `O(n^2)` means the work grows quadratically.
- `O(log n)` means the work grows slowly by repeatedly cutting the search space.

Big O ignores machine speed, programming language speed, and tiny constant details. It focuses on growth.

## Why Big O Matters

Imagine two solutions for the same problem:

```text
Input size: n = 100000

O(n)   -> about 100000 operations
O(n^2) -> about 10000000000 operations
```

Both may work on small inputs, but only the efficient one survives large inputs.

## Big O Growth Chart

```mermaid
graph LR
    A["O(1)<br/>Constant"] --> B["O(log n)<br/>Logarithmic"]
    B --> C["O(n)<br/>Linear"]
    C --> D["O(n log n)<br/>Efficient sorting"]
    D --> E["O(n^2)<br/>Nested loops"]
    E --> F["O(2^n)<br/>Exponential"]
```

From left to right, algorithms usually become slower as input grows.

## Common Complexities

| Complexity | Name | Common Example |
| --- | --- | --- |
| `O(1)` | Constant | Accessing `arr[0]` |
| `O(log n)` | Logarithmic | Binary search |
| `O(n)` | Linear | Traversing an array |
| `O(n log n)` | Linearithmic | Merge sort, heap sort |
| `O(n^2)` | Quadratic | Two nested loops |
| `O(2^n)` | Exponential | Trying every subset recursively |

## O(1): Constant Time

The number of operations does not depend on input size.

```python
def get_first(nums):
    return nums[0]
```

Even if the array has 10 elements or 10 million elements, accessing the first element takes one direct operation.

```mermaid
flowchart TD
    A["Start"] --> B["Go directly to index 0"]
    B --> C["Return value"]
    C --> D["End"]
```

Time complexity: `O(1)`

Space complexity: `O(1)`

## O(n): Linear Time

The algorithm checks every element once.

```python
def print_all(nums):
    for num in nums:
        print(num)
```

If there are `n` elements, the loop runs `n` times.

```mermaid
flowchart TD
    A["Start"] --> B["Set i = 0"]
    B --> C{"i < n?"}
    C -- "Yes" --> D["Process nums[i]"]
    D --> E["i = i + 1"]
    E --> C
    C -- "No" --> F["End"]
```

Time complexity: `O(n)`

Space complexity: `O(1)`

## O(n^2): Quadratic Time

This usually appears when there are nested loops over the same input.

```python
def print_pairs(nums):
    for i in range(len(nums)):
        for j in range(len(nums)):
            print(nums[i], nums[j])
```

For each element, we loop through all elements again.

If `n = 5`, total operations are around `25`.

If `n = 1000`, total operations are around `1000000`.

```mermaid
flowchart TD
    A["Start"] --> B["Outer loop i from 0 to n - 1"]
    B --> C["Inner loop j from 0 to n - 1"]
    C --> D["Process pair nums[i], nums[j]"]
    D --> E{"More j values?"}
    E -- "Yes" --> C
    E -- "No" --> F{"More i values?"}
    F -- "Yes" --> B
    F -- "No" --> G["End"]
```

Time complexity: `O(n^2)`

Space complexity: `O(1)`

## O(log n): Logarithmic Time

The input is reduced by a large fraction each step. Binary search is the classic example.

```python
def binary_search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
```

Each step removes half of the remaining search space.

```mermaid
flowchart TD
    A["Sorted array"] --> B["Check middle element"]
    B --> C{"Is middle the target?"}
    C -- "Yes" --> D["Return index"]
    C -- "No, target is larger" --> E["Search right half"]
    C -- "No, target is smaller" --> F["Search left half"]
    E --> B
    F --> B
```

Time complexity: `O(log n)`

Space complexity: `O(1)`

## Time Complexity vs Space Complexity

Time complexity measures how runtime grows.

Space complexity measures how extra memory grows.

Example:

```python
def copy_array(nums):
    result = []

    for num in nums:
        result.append(num)

    return result
```

The loop runs `n` times, so time is `O(n)`.

The new array stores `n` elements, so extra space is `O(n)`.

## Rules For Calculating Big O

### 1. Keep The Fastest-Growing Term

```python
for num in nums:
    print(num)

for i in range(len(nums)):
    for j in range(len(nums)):
        print(i, j)
```

This is `O(n + n^2)`, but `n^2` grows faster, so final complexity is:

```text
O(n^2)
```

### 2. Drop Constants

```python
for num in nums:
    print(num)

for num in nums:
    print(num)
```

This is `O(2n)`, but constants are ignored:

```text
O(n)
```

### 3. Different Inputs Need Different Variables

```python
def print_two_arrays(a, b):
    for x in a:
        print(x)

    for y in b:
        print(y)
```

If `a` and `b` have different sizes, complexity is:

```text
O(a + b)
```

Not `O(n)`, unless both inputs are treated as the same size.

## Today's LeetCode Problem

Problem: `1929. Concatenation of Array`

Difficulty: Easy

Concepts used:

- Array traversal
- Output array creation
- `O(n)` time
- `O(n)` space

## Problem Summary

Given an integer array `nums` of length `n`, return an array `ans` of length `2n` where:

```text
ans[i] = nums[i]
ans[i + n] = nums[i]
```

In simple words, return the array repeated twice.

Example:

```text
Input: nums = [1, 2, 1]
Output: [1, 2, 1, 1, 2, 1]
```

## Approach Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Create empty result array"]
    B --> C["Loop through nums once"]
    C --> D["Append each value to result"]
    D --> E["Loop through nums again"]
    E --> F["Append each value again"]
    F --> G["Return result"]
    G --> H["End"]
```

## Better Python Shortcut

Python allows list concatenation:

```python
return nums + nums
```

This still takes `O(n)` time because Python must create a new array of size `2n`.

It also takes `O(n)` extra space because the answer array grows with input size.

## Key Takeaways

- Big O describes how an algorithm grows as input grows.
- We usually care about the dominant term.
- Constants are ignored in Big O.
- Array traversal is usually `O(n)`.
- Creating a new array based on input size usually costs `O(n)` space.

