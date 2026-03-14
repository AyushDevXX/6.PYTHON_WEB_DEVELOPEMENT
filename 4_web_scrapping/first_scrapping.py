import pandas as pd
import numpy as np
from bs4 import BeautifulSoup
import requests

url = "https://www.flipkart.com/"
response = requests.get(url)

# print(response.text)


soup = BeautifulSoup(response.text, "html.parser")

print(soup.find("div"))

# print(type(soup.find("link")))

# tag = soup.find("link")


# res2 = requests.get(tag.attrs["href"])
# s2 = BeautifulSoup(res2.text, "html.parser")
# print(s2.find("h1"))
