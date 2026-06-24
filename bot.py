import requests
from bs4 import BeautifulSoup

TOKEN = "8490098533:AAEjJaqqTuJIY-3vJBd5qAqKrFVY22VIwZA"
CHAT_ID = "1861177724"

URLS = [
    "https://www.olx.pl/nieruchomosci/mieszkania/wynajem/zagan/",
    "https://www.olx.pl/nieruchomosci/mieszkania/wynajem/zary/"
]

for url in URLS:
    try:
        r = requests.get(url, headers={
            "User-Agent": "Mozilla/5.0"
        })

        soup = BeautifulSoup(r.text, "html.parser")

        for a in soup.find_all("a", href=True):
            href = a["href"]

            if "/d/oferta/" in href:
                if href.startswith("/"):
                    href = "https://www.olx.pl" + href

                requests.post(
                    f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                    json={
                        "chat_id": CHAT_ID,
                        "text": f"🏠 Новое объявление\n\n{href}"
                    }
                )

                break

    except Exception as e:
        print(e)
