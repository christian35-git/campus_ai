from agents.base_agent import BaseAgent

class TimetableAgent(BaseAgent):

    def __init__(self):

        super().__init__(

            "Timetable Agent",

            "Gestion de l'emploi du temps"

        )

    def execute(self, task):

        return {

            "status": "success",

            "agent": self.name,

            "result":

                "Cours demain : IA à 8h"

        }