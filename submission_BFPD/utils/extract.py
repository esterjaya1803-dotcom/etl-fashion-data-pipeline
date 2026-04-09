import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

BASE_URL = "https://fashion-studio.dicoding.dev"

def extract():

    data = []

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    def safe_extract(element, tag, class_name=None):
        try:
            if class_name:
                result = element.find(tag, class_=class_name)
            else:
                result = element.find(tag)
            return result.text.strip() if result else None
        except:
            return None

    for page in range(1, 51):

        # ===== RETRY MECHANISM (PENTING) =====
        max_retries = 3
        retry_count = 0

        while retry_count < max_retries:
            try:
                # URL
                url = BASE_URL if page == 1 else f"{BASE_URL}/page{page}"
                print(f"Scraping: {url}")

                response = requests.get(url, headers=headers, timeout=10)

                # kalau bukan 200 → skip
                if response.status_code != 200:
                    print(f"Skip halaman {page}, status: {response.status_code}")
                    break

                soup = BeautifulSoup(response.text, "html.parser")
                products = soup.find_all("div", class_="collection-card")

                # debug kalau kosong
                if not products:
                    print(f"Tidak ada produk di halaman {page}")

                for product in products:
                    title = safe_extract(product, "h3")
                    price = safe_extract(product, "span", "price")
                    rating = safe_extract(product, "span", "rating")
                    colors = safe_extract(product, "span", "colors")
                    size = safe_extract(product, "span", "size")
                    gender = safe_extract(product, "span", "gender")

                    # filter data jelek
                    if not title or not price:
                        continue

                    data.append({
                        "Title": title,
                        "Price": price,
                        "Rating": rating,
                        "Colors": colors,
                        "Size": size,
                        "Gender": gender,
                        "timestamp": datetime.now()
                    })

                time.sleep(1)
                break  # kalau sukses → keluar dari retry loop

            except requests.exceptions.RequestException as e:
                retry_count += 1
                print(f"Retry {retry_count} halaman {page} karena error: {e}")
                time.sleep(2)

                if retry_count == max_retries:
                    print(f"Skip halaman {page} setelah {max_retries} kali gagal")

    return data