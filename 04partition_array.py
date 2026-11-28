
def max_dominance_score(A, K):

    n = len(A)

    # --------------------------------
    # STEP 1: Precompute dominance scores
    # --------------------------------

    # cost[i][j] = dominance score of A[i:j+1]
    cost = [[0] * n for _ in range(n)]

    for i in range(n):

        freq = {}
        max_freq = 0

        # Extend the subarray one element at a time
        for j in range(i, n):

            num = A[j]

            # Update frequency of current element
            freq[num] = freq.get(num, 0) + 1

            # Update maximum frequency
            max_freq = max(max_freq, freq[num])

            # Store dominance score
            cost[i][j] = max_freq

    # --------------------------------
    # STEP 2: Dynamic Programming
    # --------------------------------

    # dp[k][i] = maximum score for first i elements
    # divided into exactly k non-empty subarrays

    dp = [[float('-inf')] * (n + 1) for _ in range(K + 1)]

    # Base case: zero elements and zero partitions
    dp[0][0] = 0

    # Try different numbers of partitions
    for k in range(1, K + 1):

        # We need at least k elements for k non-empty subarrays
        for i in range(k, n + 1):

            # Try every possible starting position
            # of the last subarray
            for j in range(k - 1, i):

                # Previous partitions + dominance of last subarray
                score = dp[k - 1][j] + cost[j][i - 1]

                # Keep the maximum possible score
                dp[k][i] = max(dp[k][i], score)

    # Return maximum score for exactly K partitions
    return dp[K][n]


# --------------------------------
# INPUT
# --------------------------------

N, K = map(int, input().split())

A = list(map(int, input().split()))

# --------------------------------
# OUTPUT
# --------------------------------

print(max_dominance_score(A, K))


# This is a classic **Dynamic Programming – Partition Array** problem.

# The key is to divide the array into exactly `K` contiguous subarrays such that the **sum of their dominance scores is maximized**.

# Since the constraint is \\(N \leq 300\\), we can solve this efficiently using **Dynamic Programming + Hash Maps**.

# ## **1. Understand the problem**

# You are given:

# - `N`: Number of elements in the array.
# - `K`: Exactly how many non-empty contiguous subarrays we must create.
# - `A`: The input array.

# The dominance score of a subarray is:

# \\[ Dominance = \max(\text{frequency of each element}) \\]

# For example:

# ```
# A = [2, 3, 2, 4, 2]
# ```

# Frequency:

# | Element | Frequency |
# | ------- | --------- |
# | 2       | 3         |
# | 3       | 1         |
# | 4       | 1         |

# Therefore:

# \\[ Dominance = 3 \\]

# Our objective is:

# \\[ \boxed{\text{Maximize the sum of dominance scores of exactly K subarrays}} \\]

# ## **2. DP intuition**

# Let's define:

# \\[ dp[k][i] \\]

# Meaning:

# **The maximum possible score when we divide the first&#x20;**`i`**&#x20;elements into exactly&#x20;**`k`**&#x20;non-empty contiguous subarrays.**

# For example:

# ```
# A = [2, 3, 2, 4, 2]
# ```

# Suppose we want to divide it into 2 subarrays.

# We can make different partitions:

# ```
# [2]       [3, 2, 4, 2]
# [2, 3]    [2, 4, 2]
# [2, 3, 2] [4, 2]
# [2, 3, 2, 4] [2]
# ```

# For each partition, calculate the dominance score of both subarrays and add them.

# We want the maximum result.

# ## **3. The recurrence relation**

# Suppose we want to calculate:

# \\[ dp[k][i] \\]

# We need to decide where the last subarray starts.

# Let's call that position `j`.

# Then:

# - The first `j` elements must already be divided into `k-1` subarrays.
# - The last subarray consists of elements from index `j` to `i-1`.

# Therefore:

# \\[ dp[k][i] = \max\_{0 \leq j < i} \left( dp[k-1][j] + dominance(A[j:i]) \right) \\]

# We take the maximum because the problem asks for the maximum possible score.

# **This is the most important part of the solution:** We try every possible starting position of the last subarray and choose the partition that gives the highest score.

# ## **4. Python solution (fully commented)**

# We'll use two steps:

# **Step 1:** Precalculate the dominance score of every possible subarray.

# **Step 2:** Use DP to find the maximum score for exactly `K` partitions.

# ```
# def max_dominance_score(A, K):    n = len(A)    # --------------------------------    # STEP 1: Precompute dominance scores    # --------------------------------    # cost[i][j] = dominance score of A[i:j+1]    cost = [[0] * n for _ in range(n)]    for i in range(n):        freq = {}        max_freq = 0        # Extend the subarray one element at a time        for j in range(i, n):            num = A[j]            # Update frequency of current element            freq[num] = freq.get(num, 0) + 1            # Update maximum frequency            max_freq = max(max_freq, freq[num])            # Store dominance score            cost[i][j] = max_freq    # --------------------------------    # STEP 2: Dynamic Programming    # --------------------------------    # dp[k][i] = maximum score for first i elements
# ```

# ## **5. Dry run**

# Let's take:

# ```
# N = 5K = 2A = [2, 3, 2, 4, 2]
# ```

# We need exactly two subarrays.

# | Partition           | First score | Second score | Total |
# | ------------------- | ----------- | ------------ | ----- |
# | `[2]` + `[3,2,4,2]` | 1           | 2            | 3     |
# | `[2,3]` + `[2,4,2]` | 1           | 2            | 3     |
# | `[2,3,2]` + `[4,2]` | 2           | 1            | 3     |
# | `[2,3,2,4]` + `[2]` | 2           | 1            | 3     |

# Maximum score = 3

# ## **6. Understand the two important lines**

# **First: Updating frequency**

# ```
# freq[num] = freq.get(num, 0) + 1
# ```

# This counts how many times an element occurs in the current subarray.

# For example:

# ```
# A = [2, 3, 2, 4, 2]
# ```

# After processing all elements:

# ```
# freq = {    2: 3,    3: 1,    4: 1}
# ```

# **Second: DP transition**

# ```
# score = dp[k - 1][j] + cost[j][i - 1]
# ```

# This combines two things:

# - `dp[k-1][j]`: Best score for the elements before the last subarray.
# - `cost[j][i-1]`: Dominance score of the last subarray.

# Then:

# ```
# dp[k][i] = max(dp[k][i], score)
# ```

# We keep whichever partition gives the highest score.

# ## **7. Complexity analysis**

# Let `N` be the array length and `K` the number of partitions.

# | Operation                   | Complexity            |
# | --------------------------- | --------------------- |
# | Precompute dominance scores | \\(O(N^2)\\) expected |
# | DP transitions              | \\(O(KN^2)\\)         |
# | Space                       | \\(O(N^2+KN)\\)       |

# Overall:

# \\[ \boxed{Time = O(KN^2)} \\]

# \\[ \boxed{Space = O(N^2+KN)} \\]

# With `N <= 300`, this approach is suitable.

# ## **8. What you should understand from this problem**

# This problem teaches three important DSA concepts:

# 1. **Hash Map:** Counting the frequency of elements efficiently.
# 2. **Precomputation:** Calculating the dominance score of every possible subarray beforehand.
# 3. **Partition DP:** Dividing an array into exactly `K` contiguous pieces while maximizing or minimizing some score.

# My recommendation: Focus particularly on understanding why we use `dp[k-1][j] + cost[j][i-1]`. That transition is the central idea of this problem.