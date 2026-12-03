# # Minimum Palindromic Substring Partition

# ## 1. Problem Statement

# You are given a string `S`.

# Split the string into the **minimum number of contiguous substrings** such that every substring is a palindrome.

# A palindrome is a string that reads the same forwards and backwards.

# ### Objective

# Return the minimum number of palindromic substrings required to partition the entire string.

# ### Important Conditions

# 1. Every character must belong to exactly one substring.
# 2. Substrings must be contiguous.
# 3. Consider both odd-length and even-length palindromes.
# 4. We need the minimum number of substrings, not the minimum number of cuts.

# ---

# ## 2. Example

# ### Input

# ```text
# aab
# ```

# Possible partitions:

# ```text
# a | a | b
# ```

# This gives 3 palindromic substrings.

# But we can also partition it as:

# ```text
# aa | b
# ```

# Both `aa` and `b` are palindromes.

# Therefore:

# ### Output

# ```text
# 2
# ```

# Another example:

# ```text
# Input: abacdc

# Partition: aba | cdc

# Output: 2
# ```

# ---

# # 3. Understanding the Approach

# We need to solve two things:

# 1. Identify whether a substring is a palindrome.
# 2. Find the minimum number of palindromic substrings needed to cover the string.

# We use:

# - **Expand Around Center:** To find palindromes.
# - **Dynamic Programming:** To calculate the minimum number of partitions.

# ## 4. First Understand Palindromes

# A palindrome reads the same in both directions.

# Examples:

# ```text
# a       -> palindrome
# aa      -> palindrome
# aba     -> palindrome
# abba    -> palindrome
# abc     -> not a palindrome
# ```

# There are two types of palindromes.

# ### A. Odd-length palindrome

# It has one middle character.

# Example:

# ```text
# a b a
#   ^
#  center
# ```

# We start from the middle and expand outwards.

# ```text
# a b a
# ^   ^
# ```

# The characters match, so `aba` is a palindrome.

# ### B. Even-length palindrome

# It has two middle characters.

# Example:

# ```text
# a b b a
#   ^ ^
#  center
# ```

# We start between the two middle characters and expand outwards.

# ```text
# a b b a
# ^     ^
# ```

# The characters match, so `abba` is a palindrome.

# **Important:** We must check both odd and even palindromes.

# ---

# # 5. Dynamic Programming Logic

# We create a DP array:

# ```python
# dp = [float('inf')] * (n + 1)
# ```

# ### What does dp[i] mean?

# `dp[i]` represents:

# **The minimum number of palindromic substrings required to partition the first `i` characters.**

# For example, for:

# ```text
# s = "aab"
# ```

# The indexes are:

# ```text
# Characters:  a  a  b
# Indexes:     0  1  2
# ```

# Our DP array represents:

# | DP index | Meaning |
# |---|---|
# | dp[0] | Minimum partitions for an empty string |
# | dp[1] | Minimum partitions for `"a"` |
# | dp[2] | Minimum partitions for `"aa"` |
# | dp[3] | Minimum partitions for `"aab"` |

# Initially:

# ```python
# dp = [float('inf')] * (n + 1)
# dp[0] = 0
# ```

# Why `dp[0] = 0`?

# Because an empty string requires zero palindromic substrings.

# ---

# # 6. How Does the DP Update Work?

# Suppose we discover that a substring from index `left` to index `right` is a palindrome.

# We can use this palindrome as the last substring of a partition.

# The minimum partitions required become:

# \[
# dp[right+1] = \min(dp[right+1], dp[left]+1)
# \]

# Why `right + 1`?

# Because Python slicing and our DP definition use the number of characters in the prefix.

# For example:

# ```text
# s = "aab"

# Palindrome = "aa"

# left = 0
# right = 1
# ```

# The palindrome covers indexes 0 and 1.

# It completes the first 2 characters, so we update:

# ```python
# dp[right + 1] = dp[2]
# ```

# The prefix before this palindrome is empty, so:

# ```python
# dp[left] = dp[0] = 0
# ```

# Therefore:

# ```python
# dp[2] = min(dp[2], dp[0] + 1)
# dp[2] = 1
# ```

# We need one palindrome to partition `"aa"`.

# If we discover another palindrome `"b"` at index 2:

# ```python
# left = 2
# right = 2
# ```

# Then:

# ```python
# dp[3] = min(dp[3], dp[2] + 1)
# dp[3] = 1 + 1
# dp[3] = 2
# ```

# Our final answer is:

# ```python
# dp[n]
# ```

# ---

# # 7. Complete Python Solution

# ```python
def minPalindromePartitions(s):

    n = len(s)

    # DP array
    dp = [float('inf')] * (n + 1)

    # Empty string requires zero partitions
    dp[0] = 0

    # Check every possible palindrome center
    for center in range(n):

        # --------------------------------
        # 1. Odd-length palindrome
        # --------------------------------

        left = center
        right = center

        while left >= 0 and right < n and s[left] == s[right]:

            # Update minimum partitions
            dp[right + 1] = min(dp[right + 1], dp[left] + 1)

            left -= 1
            right += 1

        # --------------------------------
        # 2. Even-length palindrome
        # --------------------------------

        left = center
        right = center + 1

        while left >= 0 and right < n and s[left] == s[right]:

            # Update minimum partitions
            dp[right + 1] = min(dp[right + 1], dp[left] + 1)

            left -= 1
            right += 1

    return dp[n]


# Input
s = input().strip()

# Output
print(minPalindromePartitions(s))
# ```

# ---

# # 8. Dry Run

# Let's take:

# ```python
# s = "aab"
# ```

# Initially:

# ```python
# dp = [0, inf, inf, inf]
# ```

# ### Step 1: Center = 0

# Odd-length palindrome:

# ```text
# a
# ```

# `left = 0`, `right = 0`.

# Characters match.

# Update:

# ```python
# dp[1] = min(dp[1], dp[0] + 1)
# dp[1] = 1
# ```

# Even-length palindrome:

# ```text
# aa
# ```

# Starting with:

# ```python
# left = 0
# right = 1
# ```

# Characters match.

# Update:

# ```python
# dp[2] = min(dp[2], dp[0] + 1)
# dp[2] = 1
# ```

# Now:

# ```python
# dp = [0, 1, 1, inf]
# ```

# ### Step 2: Center = 1

# Odd-length palindrome:

# ```text
# a
# ```

# Update:

# ```python
# dp[2] = min(dp[2], dp[1] + 1)
# ```

# Both values are 1 and 2 respectively, so `dp[2]` remains 1.

# Even-length palindrome:

# The two characters are:

# ```text
# a b
# ```

# They do not match, so stop expanding.

# ### Step 3: Center = 2

# Odd-length palindrome:

# ```text
# b
# ```

# Update:

# ```python
# dp[3] = min(dp[3], dp[2] + 1)
# dp[3] = 2
# ```

# Even-length palindrome:

# There is no valid pair to expand.

# ### Final DP Array

# ```text
# dp = [0, 1, 1, 2]
# ```

# Therefore:

# ```python
# return dp[3]
# ```

# ### Final Output

# ```text
# 2
# ```

# The optimal partition is:

# ```text
# aa | b
# ```

# ---

# # 9. Understanding Important Python Concepts

# | Python expression | Meaning |
# |---|---|
# | `len(s)` | Returns the length of the string |
# | `float('inf')` | Represents infinity |
# | `[float('inf')] * (n + 1)` | Creates a DP array initialized with infinity |
# | `dp[0] = 0` | Base case |
# | `s[left] == s[right]` | Checks whether the outer characters match |
# | `left -= 1` | Expands towards the left |
# | `right += 1` | Expands towards the right |
# | `min(a, b)` | Returns the smaller value |
# | `dp[right + 1]` | Minimum partitions for the prefix ending at `right` |

# ---

# # 10. Time and Space Complexity

# Let `N` be the length of the string.

# ### Time Complexity

# We check every possible center.

# There are `N` possible odd centers and `N` possible even centers.

# For each center, we expand outwards. In the worst case, expansion takes O(N).

# Therefore:

# \[
# \boxed{O(N^2)}
# \]

# ### Space Complexity

# We create one DP array of size `N + 1`.

# \[
# \boxed{O(N)}
# \]

# The expansion itself uses only a few variables, requiring O(1) auxiliary space.

# | Complexity | Value |
# |---|---|
# | Time | O(N²) |
# | Auxiliary Space | O(N) |

# ---

# # 11. Key Concepts to Remember

# 1. **Palindrome:** A string that reads the same forwards and backwards.
# 2. **Odd palindrome:** Has one center character, such as `aba`.
# 3. **Even palindrome:** Has two center characters, such as `abba`.
# 4. **Expand Around Center:** Start from the center and expand left and right while characters match.
# 5. **Dynamic Programming:** `dp[i]` stores the minimum palindrome partitions for the first `i` characters.
# 6. **DP Transition:**

# \[
# dp[right+1] = \min(dp[right+1], dp[left]+1)
# \]

# 7. **Final Answer:** `dp[n]`.

# ### Final Takeaway

# We don't need to generate every possible partition of the string.

# Instead, we find palindromes by expanding around their centers and use DP to keep track of the minimum number of partitions.

# **Time Complexity: O(N²)**

# **Space Complexity: O(N)**
