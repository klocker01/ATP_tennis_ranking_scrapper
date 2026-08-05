import requests
from bs4 import BeautifulSoup
import csv

url = "https://www.atptour.com/en/rankings/singles"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Referer": "https://www.atptour.com/",
    "Sec-Ch-Ua": '"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',
    "Sec-Ch-Ua-Mobile": "?0",
    "Sec-Ch-Ua-Platform": '"Windows"',
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "same-origin",
    "Upgrade-Insecure-Requests": "1"
}
players_amount = int(input("Write how much ranking players to fetch: "))

players_arr = []
try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    soup = BeautifulSoup(response.text,"html.parser")
    players = soup.select(".player-stats .lastName")
    for i,player in enumerate(players[:players_amount], 1):
        players_arr.append({"Player": player.text.strip(), "Ranking": i})
        print(f"{i} - {player.text.strip()}")
except requests.exceptions.RequestException as e:
    print("Error: ", e)

with open("data.csv", "w", newline='' ) as csvfile:
    fieldnames = ["Player", "Ranking"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames, delimiter=";")
    writer.writeheader()
    writer.writerows(players_arr)

