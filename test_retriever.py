from agents.retriever_agent import RetrieverAgent

agent = RetrieverAgent()

url = "https://en.wikipedia.org/wiki/Satya_Nadella"

content = agent.retrieve(url)

print("\nRETRIEVED CONTENT\n")
print(content[:3000])