class Coordinator:

    def __init__(self):

        self.agents = {}

    def register(self, name, agent):

        self.agents[name] = agent    

    def execute(self, agent_name, task):

        if agent_name not in self.agents:

            return "Agent introuvable."

        return self.agents[agent_name].execute(task)    