
def min_paint_cost(N, C, B, cost):

    dp = cost[0][:]

    for i in range(1, N):

        min1 = float('inf')
        min2 = float('inf')
        min_index = -1

        # Find smallest and second smallest previous costs
        for j in range(C):

            if dp[j] < min1:
                min2 = min1
                min1 = dp[j]
                min_index = j

            elif dp[j] < min2:
                min2 = dp[j]

        new_dp = [0] * C

        # Calculate current house costs
        for j in range(C):

            if j == min_index:
                new_dp[j] = cost[i][j] + min2
            else:
                new_dp[j] = cost[i][j] + min1

        dp = new_dp

    answer = min(dp)

    return answer if answer <= B else -1


# ---------------- INPUT ----------------

N = int(input())
C = int(input())
B = int(input())

cost = []

for i in range(N):
    row = list(map(int, input().split()))
    cost.append(row)

# ---------------- OUTPUT ----------------

print(min_paint_cost(N, C, B, cost))




# ============================================================
# PROBLEM: Minimum Cost to Paint Houses
# ============================================================
#
# PROBLEM STATEMENT:
#
# There are N houses arranged in a straight line.
# Each house must be painted using one of C available colors.
#
# The cost of painting the i-th house with the j-th color
# is given by cost[i][j].
#
# The following conditions must be satisfied:
#
# 1. Every house must be painted exactly one color.
#
# 2. No two adjacent houses can have the same color.
#
# 3. The total painting cost must not exceed the given
#    budget B.
#
# Your task is to determine the minimum total painting cost.
#
# If it is impossible to paint all houses within the
# given budget, print -1.
#
# ------------------------------------------------------------
# INPUT FORMAT:
# ------------------------------------------------------------
#
# First line:
# Integer N, representing the number of houses.
#
# Second line:
# Integer C, representing the number of available colors.
#
# Third line:
# Integer B, representing the maximum allowed budget.
#
# Next N lines:
# Each line contains C integers representing the painting
# costs for that particular house.
#
# ------------------------------------------------------------
# OUTPUT FORMAT:
# ------------------------------------------------------------
#
# Print a single integer:
#
# Minimum total painting cost if it does not exceed B.
#
# Otherwise, print -1.
#
# ------------------------------------------------------------
# EXAMPLE:
# ------------------------------------------------------------
#
# Input:
#
# 3
# 3
# 10
# 1 5 3
# 2 9 4
# 3 1 2
#
# Output:
#
# 6
#
# Explanation:
#
# House 1 -> Red   = 1
# House 2 -> Green = 4
# House 3 -> Blue  = 1
#
# Total cost = 1 + 4 + 1 = 6
#
# No two adjacent houses have the same color.
# Total cost is within the budget of 10.
#
# ------------------------------------------------------------
# APPROACH:
# ------------------------------------------------------------
#
# Dynamic Programming + Greedy Optimization
#
# DP STATE:
#
# dp[j] = Minimum cost of painting all houses processed
#         so far, with the current house painted color j.
#
# TRANSITION:
#
# dp_current[j] = cost[i][j] + minimum previous DP cost
#                 excluding the same color j.
#
# OPTIMIZATION:
#
# Maintain the smallest and second smallest previous DP
# values so we don't need to check every previous color.
#
# ------------------------------------------------------------
# COMPLEXITY:
# ------------------------------------------------------------
#
# Time Complexity:  O(N * C)
# Space Complexity: O(C)
#
# ============================================================
