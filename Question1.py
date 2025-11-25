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

def correct_solution(n):
    output = (n * (n + 1) // 2)
    return output

print(correct_solution(1234567890))

def other_solution(n):
    output = 0
    for i in range(1, n + 1):
        output += i
    return output


print(other_solution(1234567890))

"""
Feedback

For n = 1234567890, your Sum of Positive Integers Calculator tool incorrectly gives 762078938126809984.

However the correct answer is 762078938126809995.

I believe there is a floating-point precision error when dealing with floats.

I had the same issue in my code where I was running  return int(n * (n + 1) / 2) but it should have simply been return (n * (n + 1) // 2).

This also happens with other sufficiently large numbers.

Thank you for this nice tool otherwise.
"""