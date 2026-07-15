from ddgs import DDGS


class SearchAgent:

    def __init__(self):
        self.max_results = 5

    def search(self, name: str, context: str):

        query = f"{name} {context}"

        results = []

        try:
            with DDGS() as ddgs:

                search_results = ddgs.text(
                    query,
                    max_results=self.max_results
                )

                for item in search_results:

                    results.append(
                        {
                            "title": item.get("title", ""),
                            "url": item.get("href", ""),
                            "snippet": item.get("body", "")
                        }
                    )

        except Exception as e:
            print(e)

        return results