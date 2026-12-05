from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests


def get_all_book_prices(start_url: str) -> list[str]:
    prices = []
    current_url = start_url

    while current_url:
        response = requests.get(current_url)
        response.raise_for_status()
        # Вказуємо UTF-8, щоб символ фунта (£) відображався коректно
        response.encoding = "utf-8"

        soup = BeautifulSoup(response.text, "html.parser")

        # Знаходимо всі елементи з цінами на поточній сторінці
        price_elements = soup.select("article.product_pod p.price_color")
        for element in price_elements:
            prices.append(element.text.strip())

        # Шукаємо посилання на наступну сторінку
        next_button = soup.select_one("li.next a")
        if next_button:
            current_url = urljoin(current_url, next_button["href"])
        else:
            current_url = None

    return prices


if __name__ == "__main__":
    url = "http://toscrape.com"
    all_prices = get_all_book_prices(url)

    print(f"Всього знайдено книг: {len(all_prices)}")
    print("Перші 10 цін:", all_prices[:10])

    # За потреби можна вивести всі ціни по черзі:
    # for idx, price in enumerate(all_prices, start=1):
    #     print(f"{idx}. {price}")
