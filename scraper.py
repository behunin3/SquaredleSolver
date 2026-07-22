import requests
from bs4 import BeautifulSoup
import time
import string
import os
import sys

BASE_URL = "https://scrabble.merriam.com"
LETTER = "a"

headers = {
    "User-Agent": "Mozilla/5.0"
}

def scrape_page(letter, page_num):
    url = f"{BASE_URL}/browse/{letter}/{page_num}"
    response = requests.get(url, headers=headers)

    if response.status_code == 404:
        return None  # No more pages

    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    word_links = soup.select("#browse_words .entries ul li a")
    words = [a.get_text(strip=True) for a in word_links]

    return words

def get_letter_size(letter):
    url = f'{BASE_URL}/browse/{letter}'
    response = requests.get(url, headers=headers)

    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')    

    links = soup.select("#browse_words .entries ul li a")
    page_num = len(links)
    return page_num

def scrape_letter(letter):
    all_words = []
    page = 1
    page_nums = get_letter_size(letter)
    print(f"{letter}: {page_nums} pages")
    time.sleep(1)
    while page <= page_nums:
        # print(f"Scraping page {page}...")
        words = scrape_page(letter, page)

        if words is None:
            break  # reached end

        all_words.extend(words)
        page += 1

        time.sleep(2)  # be polite

    return all_words


if __name__ == "__main__":

    for letter in string.ascii_lowercase:
        file_name = f"scrabble_words_{letter}.txt"
        if not os.path.exists(file_name):
            words = scrape_letter(letter)
            # print(get_letter_size(LETTER))

            print(f"\nCollected {len(words)} words.")

            with open(file_name, "w") as f:
                for word in words:
                    f.write(word + "\n")

            print("Saved to file.")