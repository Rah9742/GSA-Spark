"""
SPARK SYSTEM LOG: 2025-10-19T01:21:45+0000
==============================================================

MDEwMTAwMDAwMTExMDAxMDAxMTAwMTAxMDExMTAxMDAwMTExMDEwMDAxMTExMDAxMDAxMDAwMDAwMTExMDAxMTAxMTAxMTAwMDExMDExMTEwMTExMDExMTAwMTAwMDA
wMDExMDAxMDAwMTEwMDAwMTAxMTExMDAxMDAxMDAwMDAwMTExMDEwMDAxMTAxMTExMDExMDAxMDAwMTEwMDAwMTAxMTExMDAxMDAxMDExMTAwMDEwMDAwMDAxMDAxMT
EwMDExMDExMTEwMTExMDEwMDAwMTAwMDAwMDExMDExMDEwMTExMDEwMTAxMTAwMDExMDExMDEwMDAwMDEwMDAwMDAxMTAxMTExMDExMDExMTAwMDEwMDAwMDAxMTEwM
DEwMDExMDAxMDEwMTEwMDAwMTAxMTAxMTAwMDExMDExMDAwMTExMTAwMTAwMTAxMTEw=

==============================================================

The “strength” of a number N is defined as the sum of all of N’s proper divisors, divided by N itself.

A proper divisor of a positive integer N is any divisor of N other than N itself.

The task is to find the integer N_max from the interval [60000, 100000] that has the highest strength among all numbers in the
interval.

A successful solution to this puzzle includes both the answer for this specific instance and the Python code used to generally
derive N_max for an arbitrary interval [A, B], where A and B are non-negative integers.

Five correct entries to this problem will be selected at random to be eligible for the prize.
"""

# %% My Solution
def solution(A, B):

    def sum_proper_divisors(n):
        if n <= 1:
            return 0

        total = 1  # 1 is always a proper divisor (except for n=1)
        root = int(n ** 0.5)

        for d in range(2, root + 1):
            if n % d == 0:
                total += d
                other = n // d
                if other != d and other != n:
                    total += other

        return total

    def number_strength(num):
        strength = sum_proper_divisors(num)/num
        return strength

    max_strength = float('-inf')
    max_num = None

    for num in range(A, B + 1):
        strength = number_strength(num)
        if strength > max_strength:
            max_strength = strength
            max_num = num

    return max_num

print(solution(100, 1000))
print(solution(60000, 100000))


# %% ChatGPT Solution Check
import sympy as sp

def strength(n):
    """Return the strength of n: (sum of proper divisors) / n."""
    return (sum(sp.divisors(n)) - n) / n

def strongest_number(A, B):
    """Return the number in [A, B] with maximal strength."""
    best_n = None
    best_strength = float("-inf")

    for N in range(A, B + 1):
        s = strength(N)
        if s > best_strength:
            best_strength = s
            best_n = N

    return best_strength, best_n

# Solve the specific instance
print(strongest_number(100, 1000))
print(strongest_number(60000, 100000))

