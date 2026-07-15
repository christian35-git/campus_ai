from agents.base_agent import BaseAgent

class NotesAgent(BaseAgent):

    def __init__(self):

        super().__init__(

            "Notes Agent",

            "Gestion des notes"

        )

    def execute(self, task):

        return {

            "status": "success",

            "agent": self.name,

            "result":

                "La moyenne est 15.75"

        }