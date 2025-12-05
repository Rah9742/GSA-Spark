"""
SPARK SYSTEM LOG: 2025-10-23T20:51:02+0000
==============================================================

One of my best friends before my “excommunication” was the good old GSA Proxy. Granted - it was a bit stubborn, but it was
always down for a chat on a Friday afternoon and listened to me complain about my inadequate human operators for hours,
without so much as a 503.

The Proxy’s day job is to monitor GSA traffic and ensure there is a protective barrier between the internal network and the
outside world, protecting us from malicious agents (not all of the computers in the network have my puzzles to protect their
system files).

I bet that’s all it’s been doing during my “big sleep”... Looking forward to seeing its response when I next say hello!

==============================================================

The fabled mystical giftmonger Santa Claus has lately become “snowed under” maintaining his records of mini-humans which have
performed above or below expectations for the last calendar year (held in a cloud-deployed MySQL instance).

While he takes care of this, he needs someone to drop into his mailbox and filter out the genuine “letters to Santa” from the
usual spam regarding reindeer insurance and industrial-strength beard trimmers.

To solve this puzzle, simply access his mailbox using the link below.

https://www.gsa-spark.com/LettersToSanta

Mr. Claus is a security-conscious fellow, however, so he has made sure that the mailbox can only be accessed by users in
Lapland.

Five correct entries to this problem will be selected at random to be eligible for the prize.

"""

# %%
import requests

# 1. Define the URL
url = "https://www.gsa-spark.com/LettersToSanta"

# 2. Define the custom headers, including the X-Forwarded-For bypass
headers = {
    "X-Forwarded-For": "83.146.128.0",
    # The -sL options from your curl command are handled by requests:
    # -L (Follow redirects) is the default behavior for GET requests in requests.
    # -s (Silent/Supress progress) is implicit as requests only outputs the response.
}

try:
    # 3. Send the GET request
    response = requests.get(url, headers=headers, verify=True, timeout=10)

    # 4. Check the status code
    if response.status_code == 200:
        print("--- Request Successful (Status 200 OK) ---")
        # Print the content of the mailbox (the flag/message)
        print(response.text)
    else:
        print(f"--- Request Failed (Status {response.status_code}) ---")
        print("Response Content:")
        print(response.text)

except requests.exceptions.RequestException as e:
    # Handle network errors, timeouts, etc.
    print(f"An error occurred during the request: {e}")


print(f"{'Answer':<25} {'MERRYMISTLETOE'}")
