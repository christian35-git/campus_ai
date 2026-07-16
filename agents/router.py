class Router:

    def __init__(self):
        self.rules = {
            "notes": [
                "note",
                "moyenne",
                "bulletin",
                "résultat"
            ],

            "finance": [
                "paiement",
                "facture",
                "frais"
            ],

            "timetable": [
                "emploi",
                "horaire",
                "cours"
            ]
        }


    def detect_agent(self, message):

        message = message.lower()


        for agent, keywords in self.rules.items():

            for word in keywords:

                if word in message:

                    return agent


        return None