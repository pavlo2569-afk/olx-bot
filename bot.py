import requests
import json
import time
from bs4 import BeautifulSoup

TOKEN = "8490098533:AAEjJaqqTuJIY-3vJBd5qAqKrFVY22VIwZA"
CHAT_ID = "@h0w1ux"

URLS = [
    "https://www.olx.pl/nieruchomosci/mieszkania/wynajem/zagan/",
    "https://www.olx.pl/nieruchomosci/mieszkania/wynajem/zary/"
]

sent = set()

def send(text):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": text}
    )

while True:
    try:
        for url in URLS:
            r = requests.get(url, headers={
                "User-Agent": "Mozilla/5.0"
            })

            soup = BeautifulSoup(r.text, "html.parser")

            for a in soup.find_all("a", href=True):
                href = a["href"]

                if "/d/oferta/" in href:
                    if href not in sent:
                        sent.add(href)

                        if href.startswith("/"):
                            href = "https://www.olx.pl" + href

                        send(f"🏠 Новое объявление\n\n{href}")

        time.sleep(300)

    except Exception as e:
        print(e)
        time.sleep(60)
