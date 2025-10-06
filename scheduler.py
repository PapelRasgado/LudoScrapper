import logging
import os

import schedule
import time
import subprocess
from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(format='%(levelname)s %(name)s %(asctime)s: %(message)s', level=logging.INFO)
logger = logging.getLogger("scrapper")

def job():
    subprocess.run(["python3", "scrap.py"])

SCRAP_HOUR = os.getenv("SCRAP_HOUR")
schedule.every().day.at(SCRAP_HOUR).do(job)
logger.info(f"Scrap will run every day at {SCRAP_HOUR}")

while True:
    schedule.run_pending()
    time.sleep(30)
