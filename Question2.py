"""
Jake The Unreliable Human doesn’t tell the truth 3/4 of the time.

Jake The Unreliable Human rolls a fair six sided die that only Jake The Unreliable Human can see and tells you the value on the
die. If Jake The Unreliable Human chooses to not tell the truth, Jake The Unreliable Human will always pick 6 - unless Jake The
Unreliable Human rolls a 6, in which case Jake The Unreliable Human will pick a different number with uniform probability.

Given that Jake The Unreliable Human tells you that he has a 6, what is the probability that Jake The Unreliable Human actually
 has a 6?

When calculating your answer, you do not need to consider the probability of typical human errors such as misreading the numbers
on the die or being distracted by a doughnut vendor and dropping the die through a drain cover.

Please give your answer in the form a/b where a and b are integers and the fraction a/b is in its most simplified form.

One correct entry to this problem will be selected at random to be eligible for the prize.
"""

"""
X is the RV of the number Jakes tells you.

P(True | X = 6) = P(X = 6 | True) * P(True)/ P(X = 6)

P(True | X = 6) = P(X = 6 | True) * P(True)/ [P(X = 6 | True) * P(True) + P(X = 6 | False) * P(False)]

P(True | X = 6) = (1/6) * (1/4)/ [(1/6) * (1/4) + (5/6) * (3/4)]

P(True | X = 6) = 1 / 16
"""