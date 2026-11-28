
from bisect import bisect_right


def min_amplifiers(posts, R, K):

    # Number of posts
    n = len(posts)

    # dp[k][i] represents the minimum number of amplifiers
    # needed to cover the first i posts using exactly k super amplifiers.

    # Initially, assume all states are impossible
    INF = float('inf')

    dp = [[INF] * (n + 1) for _ in range(K + 1)]

    # Base case:
    # Zero posts require zero amplifiers
    # when zero super amplifiers are used.
    dp[0][0] = 0

    # Arrays to store how many posts each amplifier can cover
    normal = [0] * n
    super_amp = [0] * n

    # Calculate the coverage endpoint for every starting post
    for i in range(n):

        # Normal amplifier covers from posts[i] to posts[i] + 2R
        # bisect_right finds the index after the last covered post.
        normal[i] = bisect_right(posts, posts[i] + 2 * R)

        # Super amplifier covers from posts[i] to posts[i] + 4R
        super_amp[i] = bisect_right(posts, posts[i] + 4 * R)

    # Dynamic Programming
    for i in range(n):

        # Try every possible number of super amplifiers used
        for k in range(K + 1):

            # Skip states that cannot be reached
            if dp[k][i] == INF:
                continue

            # OPTION 1: Use a normal amplifier

            # Find how many posts are covered
            j = normal[i]

            # Update the minimum number of amplifiers
            dp[k][j] = min(
                dp[k][j],
                dp[k][i] + 1
            )

            # OPTION 2: Use a super amplifier

            # We can use a super amplifier only if
            # we haven't already used all K super amplifiers.
            if k < K:

                # Find how many posts are covered
                j = super_amp[i]

                # Update DP state with one additional super amplifier
                dp[k + 1][j] = min(
                    dp[k + 1][j],
                    dp[k][i] + 1
                )

    # Find the minimum answer using at most K super amplifiers
    return min(dp[k][n] for k in range(K + 1))


# ---------------- INPUT ----------------

# Number of posts
N = int(input("Enter number of posts: "))

# Sorted positions of posts
posts = list(map(int, input("Enter post positions: ").split()))

# Normal amplifier radius
R = int(input("Enter R: "))

# Maximum number of super amplifiers
K = int(input("Enter K: "))


# ---------------- OUTPUT ----------------

answer = min_amplifiers(posts, R, K)

print("Minimum amplifiers required:", answer)
# Here is the complete problem statement followed by the Python solution with detailed comments, formatted for your offline DSA notes.

# # **Problem: Highway Coverage Using Normal and Super Amplifiers**



# Dynamic Programming

# Binary Search



# ## **1. Problem Statement**

# You are given an integer `N`, representing the number of posts installed along a highway, and a sorted integer array `posts[]` containing the positions of all `N` posts.

# You are also given two integers:

# - `R`: The coverage radius of a normal amplifier.
# - `K`: The maximum number of super amplifiers available.

# There are two types of amplifiers:

# **Normal Amplifier:**

# An amplifier installed at position `X` covers the interval:

# \\[ [X-R,\ X+R] \\]

# **Super Amplifier:**

# An amplifier installed at position `X` covers the interval:

# \\[ [X-2R,\ X+2R] \\]

# ### **Objective**

# Your task is to install amplifiers along the highway so that every post is covered.

# You can install amplifiers anywhere along the highway, including positions where there are no posts.

# You can use:

# - Any number of normal amplifiers.
# - At most `K` super amplifiers.

# Both types of amplifiers have equal weightage, meaning each amplifier counts as one unit.

# Find the **minimum total number of amplifiers** required to cover all the posts.

# ## **2. Input Format**

# - First line: Integer `N`, the number of posts.
# - Second line: `N` space-separated integers representing sorted post positions.
# - Third line: Integer `R`, the normal amplifier radius.
# - Fourth line: Integer `K`, the maximum number of super amplifiers.

# ## **3. Output Format**

# Print a single integer representing the minimum number of amplifiers required to cover all posts.

# ## **4. Example**

# **Input:**

# ```
# 5
# 1 3 5 7 9
# 2
# 1
# ```

# **Output:**

# ```
# 1
# ```

# **Explanation:**

# A super amplifier installed at position `5` covers:

# \\[ [5-2(2),\ 5+2(2)] \\]

# \\[ =[1,9] \\]

# All five posts are covered using just one super amplifier.

# Therefore, the minimum number of amplifiers required is `1`.

# # **5. Python Solution (Fully Commented)**

# ```
# from bisect import bisect_rightdef min_amplifiers(posts, R, K):    # Number of posts    n = len(posts)    # dp[k][i] represents the minimum number of amplifiers    # needed to cover the first i posts using exactly k super amplifiers.    # Initially, assume all states are impossible    INF = float('inf')    dp = [[INF] * (n + 1) for _ in range(K + 1)]    # Base case:    # Zero posts require zero amplifiers    # when zero super amplifiers are used.    dp[0][0] = 0    # Arrays to store how many posts each amplifier can cover    normal = [0] * n    super_amp = [0] * n    # Calculate the coverage endpoint for every starting post    for i in range(n):        # Normal amplifier covers from posts[i] to posts[i] + 2R        # bisect_right finds the index after the last covered post.        normal[i] = bisect_right(posts, posts[i] + 2 * R)        # Super amplifier covers from posts[i] to posts[i] + 4R        super_amp[i] = bisect_right(posts, posts[i] + 4 * R)
# ```

# ## **6. Complexity Analysis**

# Let `N` be the number of posts and `K` be the maximum number of super amplifiers.

# | Operation                              | Time complexity  |
# | -------------------------------------- | ---------------- |
# | Calculate coverage using binary search | \\(O(N\log N)\\) |
# | Dynamic programming                    | \\(O(NK)\\)      |
# | DP storage                             | \\(O(NK)\\)      |

# **Overall time complexity:**

# \\[ O(N\log N+NK) \\]

# **Space complexity:**

# \\[ O(NK) \\]

# ## **7. Important concepts to revise**

# - `bisect_right()` — Python binary search.
# - `float('inf')` — Represents an initially unreachable DP state.
# - `dp[k][i]` — Two-dimensional dynamic programming.
# - `min()` — Choosing the minimum among possible solutions.
# - Greedy interval coverage — Extending coverage as far right as possible.

# Note: This solution assumes R is non-negative, K is non-negative, and the post positions are sorted. The amplifier can be positioned at any real-valued point on the highway.