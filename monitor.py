import time

import requests

websites = ["https://github.com", "https://gibt-es-nicht.example", "https://20min.ch"]
intervall = 30


def pruefe(url):
    try:
        start = time.perf_counter()
        antwort = requests.get(url, timeout=5)
        dauer = time.perf_counter() - start
        if antwort.status_code < 400:
            print(f"OK: {url} ist erreichbar.({antwort.status_code}, {dauer:.2f}s)")
        else:
            print(f"DOWN: {url} ist nicht erreichbar.({antwort.status_code}, {dauer:.2f}s)")
    except requests.exceptions.RequestException as fehler:
         print(f"DOWN: {url} ist nicht erreichbar.({fehler})")

while True:
    print("--- Neue Runde ---")
    for url in websites:
        pruefe(url)
    time.sleep(intervall)             