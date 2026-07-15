from abc import ABC, abstractmethod
# ABC : Abstract Base Class

class BaseAgent(ABC):

    def __init__(self, name, description):

        self.name = name

        self.description = description

    @abstractmethod
    def execute(self, task):

        pass