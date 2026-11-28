
def count_pairs(A, D, M):

    freq = {}
    count = 0

    for num in A:

        # Calculate required remainders
        r1 = num % D
        r2 = num % M

        # Find the complementary remainder for D
        required = ((-r1) % D, r2)

        # Count previously seen matching elements
        count += freq.get(required, 0)

        # Store the current element's remainder pair
        key = (r1, r2)
        freq[key] = freq.get(key, 0) + 1

    return count


# # Input
# N = int(input("Enter array size: "))
# A = list(map(int, input("Enter array elements: ").split()))

# D = int(input("Enter D: "))
# M = int(input("Enter M: "))

# print("Total valid pairs:", count_pairs(A, D, M))
# Problem 2: Count Pairs Satisfying Divisibility Conditions
# Hashing / Arrays / Mathematics
#  Medium


# Problem Statement

# You are given an integer array A of size N and two positive integers D and M.

# Your task is to count the number of unordered pairs of indices (i, j) satisfying all the following conditions:

# 1. The indices must satisfy:
# \[
# 0\leq i<j<N
# \]

# 2. The sum of the corresponding array elements must be divisible by D:
# \[
# (A[i]+A[j])\bmod D=0
# \]

# 3. The difference between the corresponding array elements must be divisible by M:
# \[
# (A[i]-A[j])\bmod M=0
# \]

# Return the total number of pairs satisfying both divisibility conditions.

# Input Format
# - First line: Three integers N, D, and M.
# - Second line: N space-separated integers representing array A.
# Output Format

# Print a single integer representing the total number of valid pairs.

# Example

# Input:
# 4 2 2
# 2 4 6 8


# Output:
# 6


# Explanation:

# All six possible pairs satisfy both conditions:
# Pair	Sum % 2	Difference % 2
# (2, 4)	0	0
# (2, 6)	0	0
# (2, 8)	0	0
# (4, 6)	0	0
# (4, 8)	0	0
# (6, 8)	0	0

# Therefore, the answer is 6.

# Constraints (not specified in the original problem): Input limits need to be provided separately.

# Your practice summary
# Problem	Main concept	Optimized complexity
# Fibonacci Stair Jump	DP, Greedy, Fibonacci	\(O(\log N)\) with greedy
# Divisibility Pair Counting	Hash Map, Tuple Keys, Modulo	\(O(N)\) expected

# Important: Keep these two problems in your DSA revision notes. They test two particularly useful skills: identifying overlapping subproblems and converting mathematical conditions into hash-map lookups.