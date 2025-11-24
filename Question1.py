"""
Write some code to sum the numbers between 1 and n.

The answer is the sum between 1 and 1234567890 inclusive.

A correct submission to this problem includes both the requested answer and the Python code used to compute it.

Two correct entries to this problem will be selected at random to be eligible for the prize.
"""

def solution(n):
    output = n * (n + 1) / 2
    return int(output)

print(solution(1234567890))