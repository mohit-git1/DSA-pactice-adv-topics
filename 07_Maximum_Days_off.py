
def max_vacation_days(N, M, K, D):

    # Add boundary days
    # Day 0 is the left boundary
    # Day N+1 is the right boundary
    D = [0] + D + [N + 1]

    ans = 0
    # so hi my second screen

    # Try every possible left boundary
    for i in range(M - K + 1):

        # The right boundary is K+1 positions ahead
        j = i + K + 1

        # Days between these boundaries,
        # excluding the boundary days themselves
        vacation = D[j] - D[i] - 1

        ans = max(ans, vacation)

    return ans

# ============================================================
# PROBLEM: Maximum Consecutive Vacation Days
# ============================================================
#
# PROBLEM STATEMENT:
#
# Andy wants to go on a vacation to de-stress himself.
# He can take only one continuous vacation during the next
# N days, where the days are numbered from 1 to N.
#
# Andy already has M obligations scheduled on specific days.
# The i-th obligation is on day D[i].
#
# To extend his vacation, Andy is allowed to cancel
# at most K obligations.
#
# Your task is to determine the maximum number of consecutive
# vacation days Andy can take after canceling at most
# K obligations.
#
# ------------------------------------------------------------
# INPUT FORMAT:
# ------------------------------------------------------------
#
# The first line contains three integers:
#
# N - Total number of days.
# M - Number of scheduled obligations.
# K - Maximum number of obligations that can be canceled.
#
# The second line contains M space-separated integers
# representing the days on which the obligations are scheduled.
#
# All obligation days are distinct.
#
# ------------------------------------------------------------
# OUTPUT FORMAT:
# ------------------------------------------------------------
#
# Print a single integer representing the maximum number
# of consecutive vacation days Andy can take.
#
# ------------------------------------------------------------
# CONSTRAINTS:
# ------------------------------------------------------------
#
# 0 <= M <= 2 * 10^5
# 0 <= K <= M
# 1 <= D[i] <= N
#
# All obligation days are distinct.
#
# ------------------------------------------------------------
# SAMPLE INPUT:
# ------------------------------------------------------------
#
# 20 5 2
# 3 8 12 15 18
#
# SAMPLE OUTPUT:
# ------------------------------------------------------------
#
# 11
#
# ------------------------------------------------------------
# EXPLANATION:
# ------------------------------------------------------------
#
# Andy can cancel the obligations on days 8 and 12.
#
# He can then take a continuous vacation from day 4
# through day 14, giving him 11 consecutive days.
#
# ------------------------------------------------------------
# APPROACH:
# ------------------------------------------------------------
#
# Sliding Window / Two-Pointer
#
# 1. Add 0 and N+1 as virtual boundaries.
#
# 2. For each possible left boundary, skip K obligations
#    and calculate the gap to the next boundary.
#
# 3. Calculate:
#
#    D[i + K + 1] - D[i] - 1
#
# 4. Find the maximum gap.
#
# ------------------------------------------------------------
# COMPLEXITY:
# ------------------------------------------------------------
#
# Time Complexity: O(M)
# Space Complexity: O(M)
#
# ============================================================
