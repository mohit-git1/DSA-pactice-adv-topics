# #Problem 1: Fibonacci Stair Jump (Minimum Cost)
# Dynamic Programming / Greedy
#  Medium


# Problem Statement

# You are given an integer N, representing the total number of stairs, and two integers A and B.

# You start at stair 0 and need to reach stair N.

# You can jump only a Fibonacci number of steps at a time. The allowed jump lengths are:
# \[
# 1, 2, 3, 5, 8, 13, 21, \ldots
# \]

# The Fibonacci sequence is defined as:
# \[
# F(1)=1,\quad F(2)=2
# \]

# \[
# F(n)=F(n-1)+F(n-2)
# \]

# Each jump of length K has a cost of:
# \[
# Cost(K)=A+(B\times K)
# \]

# Your task is to find the minimum total cost required to reach stair N.

# Input Format
# - First line: Integer N, the total number of stairs.
# - Second line: Integer A, the fixed cost per jump.
# - Third line: Integer B, the cost per step jumped.
# Output Format

# Print a single integer representing the minimum cost to reach stair N.

# Example

# Input:
# 5
# 2
# 3


# Output:
# 17


# Explanation:

# You can jump directly from stair 0 to stair 5, since 5 is a Fibonacci number.

# Cost:
# \[
# 2+(3\times5)=17
# \]

# No cheaper combination of jumps exists.

# Constraints (not specified in the original problem): Input limits need to be provided separately.
def min_cost(N,A, B):
    fib = [1,2]

    while fib[-1] +fib[-2] <= N:
        fib.append(fib[-1] +fib[-2])

    dp = [float('inf')] * (N+1)
    
    dp[0] = 0

    for i in range(1, N+1):
        for f in fib:
            if f>i:
                break
            cost = dp[i-f]  + A + B*f
            print(f"Stair: {i}, Jump: {f}, Cost: {cost}")
            dp[i] = min(dp[i], cost)
    return dp[N]

N = int(input("Enter number of stairs (N): "))
A = int(input("Enter fixed jump cost (A): "))
B = int(input("Enter cost per step (B): "))

# Calculate and print answer
answer = min_cost(N, A, B)

print("Minimum cost:", answer)