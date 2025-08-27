import requests BeautifulSoup 
from bs4 import BeautifulSoup import BeautifulSoup
URL = "https://books.toscrape.com/"
response = requests.get(URL)
print(response.status_code)
soup = BeautifulSoup(response.text, 'html.parser')
first_book = soup.find('article', class_='product_pod')  
title = first_book.h3.a['title']
price = first_book.select_one('.price_color').text
availability = first_book.select_one('.availability').text.strip()