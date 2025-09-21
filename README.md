# Amazon Price Tracker 

Python script that tracks the price of an Amazon product and sends you an email alert when the price drops below your target threshold.

---

##  Features
- Scrapes the Amazon product page using `requests` + `BeautifulSoup`
- Extracts product title and price
- Compares price to a target threshold
- Sends an email alert via SMTP if the price is below the target
