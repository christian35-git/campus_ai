from agents.router import Router

class Coordinator:

    def __init__(self):

        self.agents = {}

        self.router = Router ()

    def register(self, name, agent):

        self.agents[name] = agent    

    def handle_request(self, message):

        agent_name = self.router.detect_agent(message)


        if agent_name is None:

            return "Je ne comprends pas la demande."


        return self.agents[agent_name].execute(message)  