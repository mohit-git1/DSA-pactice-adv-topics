# Problem: LeetCode 2653 — Sliding Subarray Beauty
# Problem statement

# You are given an integer array nums, and two integers k and x.

# For every contiguous subarray (window) of size k:
# 1. Find the x-th smallest number in that window.
# 2. If that number is negative, include it in the answer.
# 3. Otherwise, include 0.
# Return an array containing the beauty of every window.

# Example
# nums = [1, -1, -3, -2, 3]k = 3x = 2



# The windows are:
# [1, -1, -3]  -> sorted: [-3, -1, 1]
# [-1, -3, -2] -> sorted: [-3, -2, -1]
# [-3, -2, 3]  -> sorted: [-3, -2, 3]


# The second-smallest values are:
# -1, -2, -2


# Output:
# [-1, -2, -2]


class Solution:
    def getSubarrayBeauty(self, nums: list[int], k: int, x: int) -> list[int]:

        # Frequency array for numbers from -50 to 50
        freq = [0] * 101

        result = []

        # Step 1: Add the first window into frequency array
        for i in range(k):
            freq[nums[i] + 50] += 1

        # Step 2: Process every window
        for start in range(len(nums) - k + 1):

            count = 0
            beauty = 0

            # Step 3: Find the x-th smallest negative number
            for i in range(50):
                count += freq[i]

                if count >= x:
                    beauty = i - 50
                    break

            result.append(beauty)

            # Step 4: Slide the window forward
            if start + k < len(nums):

                # Remove the element leaving the window
                freq[nums[start] + 50] -= 1

                # Add the new element entering the window
                freq[nums[start + k] + 50] += 1

        return result
