from agents.search_agent import SearchAgent

agent = SearchAgent()

results = agent.search(
    "Satya Nadella",
    "CEO of Microsoft"
)

print("\nSEARCH RESULTS\n")

for index, result in enumerate(results, start=1):
    print(f"{index}. {result['title']}")
    print(result["url"])
    print(result["snippet"])
    print("-" * 80)