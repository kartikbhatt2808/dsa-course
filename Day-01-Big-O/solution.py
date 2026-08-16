from typing import List


class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums + nums


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        [1, 2, 1],
        [1, 3, 2, 1],
        [5],
    ]

    for nums in test_cases:
        print(f"nums = {nums} -> {solution.getConcatenation(nums)}")

