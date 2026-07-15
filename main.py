from agents.notes_agent import NotesAgent
from agents.finance_agent import FinanceAgent
from agents.timetable_agent import TimetableAgent
from agents.coordinator import Coordinator

# Créer le coordinateur
coordinator = Coordinator()

coordinator.register(

    "notes",

    NotesAgent()

)

# enregistrer les agents
coordinator.register(

    "finance",

    FinanceAgent()

)

coordinator.register(

    "timetable",

    TimetableAgent()

)

#test
print(

    coordinator.execute(

        "notes",

        "Donne les notes"

    )

)

