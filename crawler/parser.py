
from bs4 import BeautifulSoup
import re


def clean_price(price_text):
    if not price_text:
        return None

    cleaned = re.sub(r"[^0-9.]", "", price_text)
    return cleaned if cleaned else None


def safe_text(element):
    return element.get_text(strip=True) if element else None


def parse_products(html, category):
    soup = BeautifulSoup(html, "html.parser")

    products = []
    cards = soup.select(".cardbody")

    for card in cards:
        try:
            product_name = safe_text(card.select_one(".cardlinks"))
            price = clean_price(safe_text(card.select_one(".price")))
            supplier_name = safe_text(card.select_one(".newComFLAG"))
            supplier_location = safe_text(card.select_one(".city"))
            rating = safe_text(card.select_one(".ratingValue"))
            minimum_order_quantity = safe_text(card.select_one(".moq"))

            product_url = None
            link = card.select_one("a")
            if link and link.has_attr("href"):
                product_url = link["href"]

            if product_name:
                products.append({
                    "product_name": product_name,
                    "price": price,
                    "supplier_name": supplier_name,
                    "supplier_location": supplier_location,
                    "rating": rating,
                    "category": category,
                    "product_url": product_url,
                    "minimum_order_quantity": minimum_order_quantity,
                })

        except Exception:
            continue

    return products
