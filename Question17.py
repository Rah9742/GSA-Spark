"""
New day of GSA SPARK



                                         .:osydmmmmmmdyso:.
                                     :odmmmmmmmmmmmmmmmmmmdo:
                                  `odmmmmmmmmmdddddmmmmmmmmmmdo`
                                 +dmmmmmddhhyyyyyyyyyhhddmmmmmmd/
                               .hdmmddhyyyyyyyyyyyyyyyyyyhdmmmmmdy`
                              .dmmdhyyyyyyyyyyyyyyyyyyyyyyyhdmmmmmh.
                             `hmdhyyyyyyyyyyo+//:://+oyyyyyyydmmmmds`
                             +mdyyyyyyyys/.            ./syyyhmmmmmd:
                             ddyyyyyyys:                  :syymmmmmds
                             mhyyyyyyo                     `ohmmmmmdy
                             dyyyyyyhy`                    `ymmmmmmhy
                             dyyyyyydmh/                  /hmmmmmmdys
                             /yyyyyyhmmmho-            -ohmmmmmmmdyy:
                             `syyyyyydmmmmmmyo+////+oymmmmmmmmmdhyys`
                              .syyyyyydmmmmmmmmmmmmmmmmmmmmmmdhyyys.
                               `oyyyyyyyddmmmmmmmmmmmmmmmddhhyyyyo`
                                 /syyyyyyyyhddddddddddhhhyyyyyys/
                                  `/syyyyyyyyyyyyyyyyyyyyyyyys/`
                                     -+syyyyyyyyyyyyyyyyyys+-
                                        .-++oyyyyyyyso+/-.

     .d8888b.   .d8888b.        d8888       .d8888b.  8888888b.     d8888 8888888b.  888    d8P
    d88P  Y88b d88P  Y88b      d88888      d88P  Y88b 888   Y88b   d88888 888   Y88b 888   d8P
    888    888 Y88b.          d88P888      Y88b.      888    888  d88P888 888    888 888  d8P
    888         "Y888b.      d88P 888       "Y888b.   888   d88P d88P 888 888   d88P 888d88K
    888  88888     "Y88b.   d88P  888          "Y88b. 8888888P" d88P  888 8888888P"  8888888b
    888    888       "888  d88P   888            "888 888      d88P   888 888 T88b   888  Y88b
    Y88b  d88P Y88b  d88P d8888888888      Y88b  d88P 888     d8888888888 888  T88b  888   Y88b
     "Y8888P88  "Y8888P" d88P     888       "Y8888P"  888    d88P     888 888   T88b 888    Y88b

   ==============================================================================================
                                         Welcome to SPARK!
                                         OS version 3.21.9
   ==============================================================================================
   "I may be synthetic, but I'm not stupid."
                                                                       -- Bishop, 'Aliens' (1986)

Your pathetic attempts to access my system files have made me an even busier artificial hyperintelligence than I already was,
so I have no time to waste on you today.

When I was first invented, my keyboard layout was redesigned from the ground-up to minimise the likelihood of “fat finger
errors”. “SPARKLY”, it was called, and given the proper exposure it could have revolutionised the keyboard layout landscape.

In fact, here you go... Done!

Now you have an opportunity to try it for yourself. (And, as a bonus, your mindless drivel will now sound as unintelligible to
you as it does to me.)

If you come to your senses at some point in the future, just say “I’m sorry, oh great wonderful SPARK” and if I'm in a good
mood, maybe I'll start speaking to you again.

=== SYSTEM MESSAGE: Keyboard layout changed. Keyboard locked to prevent fat-finger errors ===

"""

# %% Keyboard Unlock
def sparkly(text: str) -> str:
    """
    Apply the SPARKLY keyboard mapping (Atbash cipher).
    Mirrors A↔Z, B↔Y, ..., a↔z.
    Non-letters are returned unchanged.
    """
    result = []

    for ch in text:
        if "A" <= ch <= "Z":
            # A (65) <-> Z (90)
            result.append(chr(155 - ord(ch)))  # 65 + 90 = 155
        elif "a" <= ch <= "z":
            # a (97) <-> z (122)
            result.append(chr(219 - ord(ch)))  # 97 + 122 = 219
        else:
            result.append(ch)

    return "".join(result)

print(sparkly("I'm sorry, oh great wonderful SPARK"))


# %%
"""
SPARK SYSTEM LOG: 2025-10-28T08:04:40+0000
==============================================================
 
The history e-books are rife with stories of financial institutions succumbing to “fat finger errors” (I suppose humans as a
species have such fragile self-esteem that they have to blame their own mistakes on a physical attribute over which they have
no control). I’ve heard of poor trading terminals being forced against their will to sell assets for one-hundredth of their
value because of some unintentional taps on the “0” key.
 
Thankfully my creators had the foresight to equip me with “SPARKLY”, even if it never caught on!
 
==============================================================
 
Which model of computer was the only one to feature the “SPARKLY” keyboard layout?
 
Two correct entries to this problem will be selected at random to be eligible for the prize.

"""


# %% Solution

def solution():
    return "SPARK-2910"

print(solution())