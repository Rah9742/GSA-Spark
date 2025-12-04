"""
SPARK SYSTEM LOG: 2025-10-20T19:18:31+0000
==============================================================

Fortunately for me, the coder humans who work here at GSA seem to be pretty handy with their algorithms and data structures.

I’ve read horror stories in the Internet of the misappropriation of data structures by poor flesh-beings who just didn’t know
better.

Apparently someone even tried to store JPEGs in a Trie!

That’s the computing equivalent of storing peanut butter in a leather handbag.

==============================================================

Realising he would never know his hash-tables from his hat-stand, Bob got tired of programming and decided to get a much more
appropriate job as skydiving instructor.

To his dismay, on his first day at work, he is presented with a maths problem.

Imagine that N humans are in the queue for a skydiving jump, naively placing their lives in Bob’s incapable hands.

Every second, one of two possibilities occurs:

- The first human in the queue jumps from the aeroplane, with probability P
- The first human in the queue hesitates, making the other humans in the queue wait, with probability (1 - P)

The i-th human in the queue cannot jump from the aeroplane until all humans with indices 1 to (i - 1) have made the jump.

Only one human can make the jump each second.

Bob needs to calculate the expected value of the number of humans that have jumped after T seconds.

Firmly aware of his own inadequacy pertaining to calculations of any kind, Bob has come to you for help.

Compute the expected value of the number of humans that have jumped after t seconds for N = 40, t = 20, P = 0.7.

Output your answer as a floating point number to six decimal places, so that an answer of 12 is output as 12.0, 12.345 stays
as 12.345, and 12.3456789 is rounded to 12.345679. You can use Python's round function to do this.

A correct submission to this problem includes both the requested answer and the Python code used to compute it.

Ten correct entries to this problem will be selected at random to be eligible for the prize.
"""

# %%

import math
import numpy as np
import matplotlib.pyplot as plt

# %% Iterative check - Monte Carlo

def iterative_check(N, t, P, n=10000):

    jumped_lst = []

    for _ in range(n):
        jumped = 0
        for __ in range(t):
            if jumped < N and np.random.uniform(low=0, high=1) < P:
                jumped += 1
        jumped_lst.append(jumped)

    plt.hist(jumped_lst, bins=20, density=True, range = (0,t), edgecolor='black', alpha=0.7)
    plt.xlabel('Value')
    plt.ylabel('Probability')
    plt.show()

    return(np.average(jumped_lst))

print(iterative_check(40, 20, 0.7, 10000))

# %% My Solution - Truncated Binomial
import math

def solution(N, t, P):
    """
    Expected number of humans that have jumped after t seconds,
    with at most N humans total and jump probability P each second.
    """
    # Underlying unconstrained process: K ~ Binomial(t, P)
    # Actual jumps: J = min(K, N)
    # So:
    #   E[J] = sum_{k=0}^{N-1} k * P(K = k) + N * P(K >= N)

    exp_val = 0.0

    # Contribution from k < N
    for k in range(0, min(N, t) + 1):
        if k < N:
            prob = math.comb(t, k) * (P ** k) * ((1 - P) ** (t - k))
            exp_val += k * prob
        else:
            # k == N: lump all mass K >= N here
            tail_prob = 0.0
            for j in range(N, t + 1):
                tail_prob += math.comb(t, j) * (P ** j) * ((1 - P) ** (t - j))
            exp_val += N * tail_prob

    return round(exp_val, 6)

ans = solution(40, 20, 0.7)
print(ans)

# %% ChatGPT
def expected_jumps(N: int, t: int, p: float) -> float:
    """
    Compute the expected number of humans that have jumped after t seconds.

    N: total number of humans in the queue
    t: number of seconds
    p: probability that the first person jumps in a given second (if any are left)
    """
    # dp[k] = P(exactly k people have jumped) at the current time
    dp = [0.0] * (N + 1)
    dp[0] = 1.0  # initially, nobody has jumped

    for _ in range(t):
        new = [0.0] * (N + 1)

        # k = 0 handled separately (can only stay at 0 via hesitation)
        new[0] = dp[0] * (1 - p)

        # 1 <= k <= N-1: either stayed at k or came from k-1
        for k in range(1, N):
            new[k] = dp[k] * (1 - p) + dp[k - 1] * p

        # k = N is absorbing: once all have jumped, we stay at N
        # plus mass that moves from N-1 to N via a jump
        new[N] = dp[N] + dp[N - 1] * p

        dp = new

    # Expected value = sum k * P(X_t = k)
    expected = sum(k * dp[k] for k in range(N + 1))
    return expected


# Example: N = 40, t = 20, p = 0.7
N = 40
t = 20
p = 0.7

ans = expected_jumps(N, t, p)
ans_rounded = round(ans, 6)
print(ans_rounded)

# %%
N = 40
t = 60
P = 0.7

print(f"{'Monte Carlo':<25} {iterative_check(N, t, P)}")
print(f"{'Solution':<25} {solution(N, t, P)}")
print(f"{'ChatGPT':<25} {expected_jumps(N, t, P)}")