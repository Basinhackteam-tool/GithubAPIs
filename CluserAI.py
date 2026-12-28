import os
import time
import requests
from datetime import datetime

API_URL = "https://api.cluserai.xyz/api"
API_KEY = os.getenv("cpa.cd61d5d34365ee507e69d0dd46ff428fa1f2c5eb41ce1efcd6a1854dce642a98")

if not API_KEY:
    raise SystemExit("CLUSERAI_API_KEY ortam değişkeni tanımlanmamış!")

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "message": "CluserAI API bağlantı testi"
}

print("CluserAI API testi başlatıldı.")
print("Endpoint:", API_URL)
print("-" * 45)

start = time.perf_counter()

try:
    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=20
    )

    elapsed = time.perf_counter() - start

    print("HTTP Durumu:", response.status_code)
    print("Yanıt Süresi:", round(elapsed * 1000, 2), "ms")
    print("Tarih:", datetime.now().isoformat())

    if response.ok:
        print("Durum: API yanıt verdi.")
    else:
        print("Durum: API hata döndürdü.")
        print("Yanıt:", response.text[:500])

except requests.exceptions.Timeout:
    print("Hata: API zaman aşımına uğradı.")

except requests.exceptions.RequestException as error:
    print("Bağlantı hatası:", error)
