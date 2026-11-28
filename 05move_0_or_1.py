
# ============================================================
# PROBLEM: Minimum Adjacent Swaps to Group Identical Characters
# ============================================================
#
# PROBLEM STATEMENT:
#
# You are given a binary string S consisting only of '0' and '1'.
#
# Your task is to find the minimum number of adjacent swaps
# required to make all identical characters appear together
# in one contiguous block.
#
# You have two choices:
#
# 1. Group all '1' characters together.
# 2. Group all '0' characters together.
#
# An adjacent swap means swapping two neighboring characters.
#
# Return the minimum number of swaps required among both options.
#
# INPUT FORMAT:
# A single line containing a binary string S.
#
# OUTPUT FORMAT:
# Print a single integer representing the minimum number
# of adjacent swaps required.
#
# EXAMPLE:
#
# Input:
# 100101
#
# Output:
# 1
#
# Explanation:
# The zeros are at positions [1, 2, 4].
# We can group them together using one adjacent swap.
#
# ============================================================
# SOLUTION: GREEDY + MEDIAN
# ============================================================

def min_adjacent_swaps(S):

    # Step 1: Store the positions of all 1s and 0s
    ones = []
    zeros = []

    for i in range(len(S)):

        if S[i] == '1':
            ones.append(i)
        else:
            zeros.append(i)

    # Step 2: Calculate minimum swaps for grouping
    # a particular character together
    def calculate_swaps(positions):

        # If there are zero or one occurrences,
        # no swaps are required
        if len(positions) <= 1:
            return 0

        # Step 3: Normalize the positions
        # We subtract the occurrence index from
        # each original position.
        adjusted = []

        for i in range(len(positions)):
            adjusted.append(positions[i] - i)

        # Step 4: Find the median
        # Median minimizes the sum of absolute distances
        median = adjusted[len(adjusted) // 2]

        # Step 5: Calculate total movement
        swaps = 0

        for pos in adjusted:
            swaps += abs(pos - median)

        return swaps

    # Step 6: Calculate swaps for grouping all 1s
    swaps_ones = calculate_swaps(ones)

    # Step 7: Calculate swaps for grouping all 0s
    swaps_zeros = calculate_swaps(zeros)

    # Step 8: Return the minimum of both options
    return min(swaps_ones, swaps_zeros)


# ============================================================
# INPUT
# ============================================================

S = input("Enter binary string: ").strip()

# ============================================================
# OUTPUT
# ============================================================

answer = min_adjacent_swaps(S)

print("Minimum adjacent swaps:", answer)


# ============================================================
# EXPLANATION / DRY RUN
# ============================================================
#
# Input:
# S = "100101"
#
# Step 1: Find positions of 1s and 0s.
#
# ones  = [0, 3, 5]
# zeros = [1, 2, 4]
#
# ------------------------------------------------------------
# OPTION 1: GROUP ALL 1s
# ------------------------------------------------------------
#
# Original positions:
# [0, 3, 5]
#
# Normalize positions by subtracting their indexes:
#
# adjusted = [0-0, 3-1, 5-2]
#          = [0, 2, 3]
#
# Find median:
# median = 2
#
# Calculate swaps:
#
# abs(0 - 2) = 2
# abs(2 - 2) = 0
# abs(3 - 2) = 1
#
# Total swaps = 2 + 0 + 1 = 3
#
# swaps_ones = 3
#
# ------------------------------------------------------------
# OPTION 2: GROUP ALL 0s
# ------------------------------------------------------------
#
# Original positions:
# [1, 2, 4]
#
# Normalize positions:
#
# adjusted = [1-0, 2-1, 4-2]
#          = [1, 1, 2]
#
# Find median:
# median = 1
#
# Calculate swaps:
#
# abs(1 - 1) = 0
# abs(1 - 1) = 0
# abs(2 - 1) = 1
#
# Total swaps = 0 + 0 + 1 = 1
#
# swaps_zeros = 1
#
# ------------------------------------------------------------
# FINAL ANSWER
# ------------------------------------------------------------
#
# min(swaps_ones, swaps_zeros)
#
# min(3, 1) = 1
#
# Output: 1
#
# ============================================================
# UNDERSTANDING THE IMPORTANT CONCEPTS
# ============================================================
#
# 1. POSITION ARRAY:
#    Store the indexes of identical characters.
#
# 2. NORMALIZATION:
#    positions[i] - i removes the spacing caused by
#    the requirement that all characters must be adjacent.
#
# 3. MEDIAN:
#    The median minimizes the sum of absolute distances.
#
# 4. GREEDY:
#    We independently calculate the minimum swaps for
#    grouping 0s and grouping 1s, then choose the smaller.
#
# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Time Complexity:  O(N)
# Space Complexity: O(N)
#
# ============================================================
