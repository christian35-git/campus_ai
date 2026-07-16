from agents.coordinator import Coordinator
from agents.notes_agent import NotesAgent
from agents.finance_agent import FinanceAgent
from agents.timetable_agent import TimetableAgent

# Créer le coordinateur
coordinator = Coordinator()

# Enregistrer les agents
coordinator.register("notes", NotesAgent())
coordinator.register("finance", FinanceAgent())
coordinator.register("timetable", TimetableAgent())

# Test
question = "comment mon facture"

response = coordinator.handle_request(question)

print(response)