import requests
from bs4 import BeautifulSoup
import smtplib
from dotenv import load_dotenv
import os
load_dotenv()
import pprint
my_email = os.getenv("MY_EMAIL")
password = os.getenv("PASSWORD")
smtp_address = os.getenv("SMTP_ADDRESS")

url="https://www.amazon.com/Instant-Pot-Plus-60-Programmable/dp/B075CYMYK6?th=1"
headers={"Accept-Language":"fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7",
"User-Agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36"
         }
response=requests.get(url, headers=headers)
contents=response.text
soup=BeautifulSoup(contents, "html.parser")

price=soup.find(name="span", class_="a-offscreen").getText()
floating_price=float(price.split('$')[1])

title=soup.find(name="span",id="productTitle").getText()
target_price=100

if floating_price<target_price:
    text=f"{title} is now ${floating_price}\n{url}"
    with smtplib.SMTP(smtp_address, port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=my_email,
            msg=f"Subject:Amazon Price Alert!\n\n{text}".encode("utf-8")
        )
