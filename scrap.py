import logging
import shutil

from bs4 import BeautifulSoup
import requests
import time, random


logging.basicConfig(format='%(levelname)s %(name)s %(asctime)s: %(message)s', level=logging.INFO)
logger = logging.getLogger("scrapper")

logger.info("Scrapper started")
session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
})

allowed_ufs = ["AL", "BA", "CE", "MA", "PE", "PI", "PB", "RN", "SE"]

games = []
multgames = []

base_url = "https://ludopedia.com.br/leiloes/ultimas-24-horas?v=ultimas-24-horas&pagina=%d"
page_count = 1
while True:
    url = base_url % page_count
    logger.info(f"Searching {url}")
    page = session.get(url, timeout=10)
    soup = BeautifulSoup(page.text, "html.parser")

    if soup.select_one('span.text-muted:-soup-contains("Nenhum Jogo encontrado")'):
        break

    items = soup.find_all("div", {"class": "item-leilao"})

    for item in items:
        link = item.find("a")["href"]

        if "id_jogo" in link:
            multgames.append(link)
        else:
            games.append(link)

    page_count += 1


infos = []

for game in games:
    time.sleep(random.uniform(2, 10))
    logger.info(f"Searching {game}")

    page = session.get(game, timeout=10)
    soup = BeautifulSoup(page.text, "html.parser")

    info = soup.find("div", {"class": "row-info"})

    media_body = info.find('div', class_='media-body')

    texts = list(media_body.stripped_strings)

    location = texts[1]
    uf = location.strip("()").split("/")[-1]
    if uf not in allowed_ufs:
        continue

    name_tag = (info.select_one('b:-soup-contains("Ficha :") + a') or
            info.select_one('b:-soup-contains("Tipo :") + a'))

    select_tag = soup.find('select', {"id": "vl_lance"})
    first_option = select_tag.find('option')

    image = soup.find("img", {"id": "main-image"})

    end_time = soup.find("span", class_="count-down")["data-dt_hr_fim"]

    infos.append({
        "name": name_tag.get_text(strip=True),
        "image": image["src"],
        "link": game,
        "uf": uf,
        "end_time": end_time,
        "price": first_option.text.strip()
    })

with open("template/template.html", "r", encoding="utf-8") as f:
    html_template = f.read()

with open("template/card_template.html", "r", encoding="utf-8") as f:
    card_template = f.read()

infos.sort(key=lambda x: x["end_time"])

cards_html = "".join([card_template.format(**item) for item in infos])
html_final = html_template.format(cards=cards_html)

with open("data/jogos.html", "w", encoding="utf-8") as f:
    f.write(html_final)

shutil.copy("template/style.css", "data/style.css")
shutil.copy("template/countdown.js", "data/countdown.js")
logger.info("Scrapper finished")

