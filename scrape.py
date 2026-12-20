import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/IBM"

headers = {
    "User-Agent": "MyPythonScraper/1.0 (https://github.com/1v4n0ff; info@contenidoz.com)"
}

response = requests.get(url, headers=headers)
response.raise_for_status()  # Raises an error if the status code isn't 200

soup = BeautifulSoup(response.text, "html.parser")
print(soup.title.text)