
from crawler.utils import create_session, fetch_page, logger
from crawler.parser import parse_products
from crawler.config import BASE_URL, CATEGORIES
import pandas as pd

class IndiaMartScraper:

    def __init__(self):
        self.session = create_session()

    def scrape_category(self, category_url):
        url = BASE_URL + category_url

        html = fetch_page(url, self.session)

        if not html:
            return []

        category_name = category_url.replace(".html", "")

        products = parse_products(html, category_name)

        logger.info(f"Collected {len(products)} products from {category_name}")

        return products

    def scrape_all(self):
        all_products = []

        for category in CATEGORIES:
            products = self.scrape_category(category)
            all_products.extend(products)

        return pd.DataFrame(all_products)
