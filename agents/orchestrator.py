from agents.search_agent import SearchAgent
from agents.retriever_agent import RetrieverAgent
from agents.profile_agent import ProfileAgent
from agents.validator_agent import ValidatorAgent


class Orchestrator:

    def __init__(self):
        self.search_agent = SearchAgent()
        self.retriever_agent = RetrieverAgent()
        self.profile_agent = ProfileAgent()
        self.validator_agent = ValidatorAgent()

    def generate_profile(self, name, context):

        search_results = self.search_agent.search(name, context)

        documents = []

        for result in search_results:

            content = self.retriever_agent.retrieve(result["url"])

            documents.append(
                {
                    "title": result["title"],
                    "url": result["url"],
                    "content": content
                }
            )

        profile = self.profile_agent.generate_profile(
            name,
            context,
            documents
        )

        profile = self.validator_agent.validate(profile)

        return profile