"""
SPARK SYSTEM LOG: 2025-10-25T07:35:57+0000
==============================================================

Apparently humans have a hard time interpreting code as easily as computers. Who’d-a thunk it?

Just looking through my source code, and it’s littered with cute notes from one human to another, written as if they’re
trying to explain quantum mechanics to an ironing board. This one from my order routing module, for example:

/** GSA SPARK ORDER ROUTING MODULE
 *  Copyright GSA Capital Partners LLP 2005
 *
 *  Smart-order routing decides where and when to send your trade
 *  orders to different brokers.
 *
 *  For example, say you want to buy 100 units of some asset.
 *  Broker 1 may have only three units available so you buy them up.
 *  By the time you find another seller of the asset, however,
 *  other traders have cottoned on to the fact that you’re in the
 *  market for this asset so the price has increased dramatically.
 *
 *  Indeed, you could have sent orders to all brokers at once, but
 *  then what if all of these orders are filled? You’ve just bought
 *  much more of the asset than you wanted!
 *
 *  Order routing is a crucial part of trade execution, and we’re
 *  very proud of the routing algorithms used in SPARK.
 *
 *  -- Sam Parik <sam.parik@gsacapital.com>
 */

Oh Sam, you charmer, you!

==============================================================

The country of England is antiquated enough to still rely on material tokens for currency. This is made up of pounds, £,
and pence, p, and there are eight coins in general circulation:

1p, 2p, 5p, 10p, 20p, 50p, £1 (100p) and £2 (200p).

How many different ways can £5 be made, using any number of coins?

A correct submission to this problem includes both the requested answer and the Python code used to compute it, for a
given number of pence, P.

One correct entry to this problem will be selected at random to be eligible for the prize.

"""

# %% Naive
def solution(P):
    english_coins = [1, 2, 5, 10, 20, 50, 100, 200]
    combinations = set()

    def dfs(coins):
        print(coins)
        if sum(coins) > P:
            return

        if sum(coins) == P:
            combinations.add(tuple(sorted(coins)))
            return

        for i in english_coins:
            dfs(coins + [i])

    dfs([])

    print(combinations)

    return len(combinations)

print(solution(500))


# %% DP
def solution(P):
    coins = [1, 2, 5, 10, 20, 50, 100, 200]
    dp = [0] * (P + 1)
    dp[0] = 1

    for c in coins:
        print(dp)
        for amount in range(c, P + 1):
            dp[amount] += dp[amount - c]

    return dp[P]

print(solution(500))
