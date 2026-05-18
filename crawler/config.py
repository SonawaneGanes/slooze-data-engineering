
BASE_URL = "https://dir.indiamart.com/impcat/"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

REQUEST_TIMEOUT = 15
MAX_RETRIES = 3
RETRY_DELAY = 3

CATEGORIES = [
    "industrial-plants-machinery.html",
    "electronic-products.html",
    "solar-power-plants.html",
    "textile-machinery.html"
]
