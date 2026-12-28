import time

import requests
from prometheus_client import Gauge, start_http_server

websites = ["https://github.com", "https://gibt-es-nicht.example", "https://20min.ch", "https://blick.ch"]
intervall = 30

erreichbar = Gauge("website_erreichbar", "1 = erreichbar, 0 = nicht erreichbar", ["url"])
antwortzeit = Gauge("website_antwortzeit_sekunden", "Antwortzeit in Sekunden", ["url"])

def pruefe(url):
    try:
        start = time.perf_counter()
        antwort = requests.get(url, timeout=5)
        dauer = time.perf_counter() - start
        if antwort.status_code < 400:
            erreichbar.labels(url=url).set(1)
            antwortzeit.labels(url=url).set(dauer)
            print(f"OK: {url} ist erreichbar.({antwort.status_code}, {dauer:.2f}s)")
    
        else:
            erreichbar.labels(url=url).set(0)
            print(f"DOWN: {url} ist nicht erreichbar.({antwort.status_code}, {dauer:.2f}s)")
    except requests.exceptions.RequestException as fehler:
        erreichbar.labels(url=url).set(0)
        print(f"DOWN: {url} ist nicht erreichbar.({fehler})")

if __name__ == "__main__":
    start_http_server(8000)

    while True:
        print("--- Neue Runde ---")
        for url in websites:
            pruefe(url)
        time.sleep(intervall)