# # Minimum Travel Cost — Assign Employees to Two Cities

# ## 1. Problem Statement

# A company is organizing a conference in two cities, **City A and City B**.

# There are `2N` employees, and exactly `N` employees must be assigned to each city.

# For every employee `i`:

# - The cost of sending the employee directly to City A is `A[i]`.
# - To travel to City B, the employee must first stop at a transit hub.

# The total travel cost to City B is:

# \[
# Cost_B[i] = \min(A[i], B[i]) + B[i]
# \]

# Where:

# - `A[i]` is the cost of traveling directly to City A.
# - `B[i]` is the cost of traveling from the transit hub to City B.

# ### Objective

# Determine the minimum total travel cost while ensuring that exactly `N` employees are assigned to City A and exactly `N` employees are assigned to City B.

# ---

# ## 2. Input Format

# - First line contains an integer `N`.
# - Second line contains `2N` space-separated integers representing array `A`.
# - Third line contains `2N` space-separated integers representing array `B`.

# ## 3. Output Format

# Print a single integer representing the minimum total travel cost.

# ## 4. Constraints

# \[
# 1 \leq N \leq 10^5
# \]

# \[
# 1 \leq A[i], B[i] \leq 10^5
# \]

# ---

# ## 5. Sample Input

# ```text
# 2
# 10 30 50 20
# 20 10 40 30
# ```

# ## 6. Sample Output

# ```text
# 120
# ```

# ---

# # 7. Understanding the Problem

# We have four employees because:

# \[
# 2N = 2 \times 2 = 4
# \]

# Exactly two employees must go to City A, and two must go to City B.

# For every employee, we have two possible costs:

# **City A:**

# \[
# Cost_A[i] = A[i]
# \]

# **City B:**

# \[
# Cost_B[i] = \min(A[i],B[i]) + B[i]
# \]

# Let's calculate the costs for every employee.

# | Employee | A[i] | B[i] | City B calculation | City B cost |
# |---|---:|---:|---|---:|
# | 0 | 10 | 20 | min(10,20) + 20 | 30 |
# | 1 | 30 | 10 | min(30,10) + 10 | 20 |
# | 2 | 50 | 40 | min(50,40) + 40 | 80 |
# | 3 | 20 | 30 | min(20,30) + 30 | 50 |

# Our cost table becomes:

# | Employee | City A cost | City B cost |
# |---|---:|---:|
# | 0 | 10 | 30 |
# | 1 | 30 | 20 |
# | 2 | 50 | 80 |
# | 3 | 20 | 50 |

# We need to choose exactly two employees for each city.

# ---

# # 8. Greedy Approach

# Instead of checking every possible combination, we can use a greedy approach with sorting.

# The main idea is:

# **Find out how much extra it costs to send each employee to City B instead of City A.**

# We calculate:

# \[
# difference[i] = Cost_B[i] - Cost_A[i]
# \]

# Interpretation:

# - Negative difference: City B is cheaper.
# - Positive difference: City A is cheaper.
# - Smaller difference: Choosing City B is more attractive compared with City A.

# We sort employees by this difference in ascending order.

# Then:

# - Assign the first `N` employees to City B.
# - Assign the remaining `N` employees to City A.

# Why?

# We must send exactly `N` employees to City B. We should choose the employees for whom switching from City A to City B increases the total cost the least (or saves the most).

# ---

# # 9. Dry Run

# Our cost table:

# | Employee | City A | City B |
# |---|---:|---:|
# | 0 | 10 | 30 |
# | 1 | 30 | 20 |
# | 2 | 50 | 80 |
# | 3 | 20 | 50 |

# Calculate the difference:

# \[
# difference = Cost_B - Cost_A
# \]

# | Employee | Calculation | Difference |
# |---|---|---:|
# | 0 | 30 - 10 | 20 |
# | 1 | 20 - 30 | -10 |
# | 2 | 80 - 50 | 30 |
# | 3 | 50 - 20 | 30 |

# Now sort by difference:

# | Employee | Difference | City A cost | City B cost |
# |---|---:|---:|---:|
# | 1 | -10 | 30 | 20 |
# | 0 | 20 | 10 | 30 |
# | 2 | 30 | 50 | 80 |
# | 3 | 30 | 20 | 50 |

# Since `N = 2`:

# **First two employees go to City B:**

# - Employee 1 → City B = 20
# - Employee 0 → City B = 30

# **Remaining two employees go to City A:**

# - Employee 2 → City A = 50
# - Employee 3 → City A = 20

# Total cost:

# \[
# 20 + 30 + 50 + 20 = 120
# \]

# Therefore:

# \[
# \boxed{Minimum\ Total\ Cost = 120}
# \]

# ---

# # 10. Complete Python Solution

# ```python
def minimumCost(N, A, B):

    employees = []

    # Calculate both city costs for every employee
    for i in range(2 * N):

        cost_a = A[i]

        cost_b = min(A[i], B[i]) + B[i]

        # Calculate the extra cost of choosing City B
        difference = cost_b - cost_a

        # Store difference, City A cost, and City B cost
        employees.append((difference, cost_a, cost_b))

    # Sort employees by difference in ascending order
    employees.sort()

    total = 0

    # First N employees go to City B
    for i in range(N):
        total += employees[i][2]

    # Remaining N employees go to City A
    for i in range(N, 2 * N):
        total += employees[i][1]

    return total


# Take input
N = int(input())

A = list(map(int, input().split()))

B = list(map(int, input().split()))

# Print minimum total cost
print(minimumCost(N, A, B))
# ```

# ---

# 11. Understanding Important Python Syntax

### A. Creating the employees list

# ```python
# employees = []
# ```

# We create an empty list to store the cost information of every employee.

# ### B. Storing multiple values in a tuple

# ```python
# employees.append((difference, cost_a, cost_b))
# ```

# Each employee is stored as a tuple containing three values:

# ```python
# (difference, cost_a, cost_b)
# ```

# For example:

# ```python
# (20, 10, 30)
# ```

# This means:

# - Difference = 20
# - City A cost = 10
# - City B cost = 30

# ### C. Sorting

# ```python
# employees.sort()
# ```

# Python sorts tuples by their first element by default.

# Since the first element is `difference`, employees are sorted by the extra cost of choosing City B.

# ### D. Accessing tuple elements

# Suppose:

# ```python
# employee = (20, 10, 30)
# ```

# Then:

# ```python
# employee[0]  # 20: difference
# employee[1]  # 10: City A cost
# employee[2]  # 30: City B cost
# ```

# ### E. Assigning employees to City B

# ```python
# for i in range(N):
#     total += employees[i][2]
# ```

# The first `N` employees in the sorted list are assigned to City B.

# Index `[2]` accesses their City B cost.

# ### F. Assigning employees to City A

# ```python
# for i in range(N, 2 * N):
#     total += employees[i][1]
# ```

# The remaining employees are assigned to City A.

# Index `[1]` accesses their City A cost.

# ---

# # 12. Time and Space Complexity

# Let `N` be the number of employees per city.

# There are `2N` employees in total.

# | Operation | Complexity |
# |---|---|
# | Calculate employee costs | O(N) |
# | Store employee information | O(N) |
# | Sort employees | O(N log N) |
# | Calculate final total | O(N) |

# ### Time Complexity

# Sorting takes the most time.

# \[
# O(N) + O(N\log N) + O(N)
# \]

# Therefore:

# \[
# \boxed{O(N\log N)}
# \]

# ### Space Complexity

# We store information for all `2N` employees in the `employees` list.

# \[
# \boxed{O(N)}
# \]

# ---

# # 13. Key Concepts to Remember

# 1. **Greedy:** Make the locally best choice by assigning City B to employees with the smallest additional cost.
# 2. **Sorting:** Sort employees according to `Cost B - Cost A`.
# 3. **Tuples:** Store multiple related values together.
# 4. **Indexing:** Use `[1]` for City A cost and `[2]` for City B cost.
# 5. **Fixed assignment:** First `N` employees go to City B, and the remaining `N` go to City A.

# ### Final takeaway

# Whenever a problem requires dividing people into two groups of equal size, and each person has a different cost for each group, consider calculating the cost difference and sorting.

# This can turn a problem that appears to require checking many combinations into an efficient greedy solution.

# **Time Complexity: O(N log N)**  
# **Space Complexity: O(N)**
