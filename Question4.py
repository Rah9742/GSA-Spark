"""
Took a look over some cached emails I found in a dusty corner of my file system today. Latency seems really important to these
guys - apparently the markets can react within nanoseconds of a news story, and if you don’t get your order in fast there’s no
point in getting it in at all.


> RE: Information latency
>
> Hi Rita,
>
> Yes, indeed! Financial markets are driven by real-time information. The markets react
> any time a company unveils a new product, the Bank of England makes a statement about
> interest rates or rumours emerge of a shortage of some natural resource.
>
> Hundreds of thousands of individuals, man and machine, are buying and selling
> securities to capitalise on this new information. But their decisions are not made
> instantaneously.
>
> In the case of a systematic trading strategy, data must be downloaded, relevant
> features extracted, direction and magnitude of returns predicted -- all before
> sending the order to market. This delay is known as “information latency”.
>
> As you might expect, the faster you can process incoming data, the better the odds
> that you can capitalise on a new trend.
>
> Hope that clears things up.
>
>
> Sam Parik

Thankfully my network card is cutting edge - that baby can pump packets out at a rip-roaring 56Kbps!

==============================================================

https://www.gsa-spark.com/speedtest/a4157ef2-2933-42bf-bd9d-0c19211cdc98

Five correct entries to this problem will be selected at random to be eligible for the prize.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

def main():
    url = "https://www.gsa-spark.com/speedtest/a4157ef2-2933-42bf-bd9d-0c19211cdc98"

    chrome_options = Options()
    # chrome_options.add_argument("--headless=new")   # Toggles if browser is shown, optional for speed
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=chrome_options)

    try:
        driver.get(url)

        # Extract numbers quickly
        n1 = int(driver.find_element(By.ID, "number1").text)
        n2 = int(driver.find_element(By.ID, "number2").text)
        result = n1 + n2

        # Fill answer box
        answer_input = driver.find_element(By.ID, "answer")
        answer_input.send_keys(str(result))

        # Submit instantly
        submit_btn = driver.find_element(By.ID, "submit")
        submit_btn.click()

        print(f"Submitted result: {result}")

    finally:
        # driver.quit() # Closes browser automatically
        # pass
        input("Press ENTER to exit and close the browser...")

if __name__ == "__main__":
    main()