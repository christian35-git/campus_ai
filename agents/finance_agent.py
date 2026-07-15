from agents.base_agent import BaseAgent

class FinanceAgent(BaseAgent):

    def __init__(self):

        super().__init__(

            "Finance Agent",

            "Gestion financière"

        )

    def execute(self, task):

        return {

            "status": "success",

            "agent": self.name,

            "result":

                "Paiement validé"

        }