import requests
from bs4 import BeautifulSoup


class RetrieverAgent:

    def __init__(self):
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/137.0.0.0 Safari/537.36"
            )
        }

    def retrieve(self, url):

        try:

            response = requests.get(
                url,
                headers=self.headers,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            for tag in soup([
                "script",
                "style",
                "noscript",
                "header",
                "footer",
                "nav",
                "aside"
            ]):
                tag.decompose()

            article = soup.find("article")

            if article:
                text = article.get_text(" ", strip=True)
            else:
                text = soup.get_text(" ", strip=True)

            text = " ".join(text.split())

            return text[:15000]

        except Exception as e:
            print(f"Retriever Error: {e}")
            return ""