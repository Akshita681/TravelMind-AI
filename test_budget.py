
from agents.destination_agent import destination_research_agent
from agents.itinerary_agent import itinerary_planning_agent
from agents.budget_agent import budget_optimization_agent

print("Generating destination research...")

research = destination_research_agent(
    destination="Goa, India",
    budget=20000,
    interests="Beaches, food, sightseeing",
    duration=3
)

print("\nGenerating itinerary...")

itinerary = itinerary_planning_agent(
    destination="Goa, India",
    duration=3,
    interests="Beaches, food, sightseeing",
    budget=20000,
    research=research
)

print("\nGenerating budget report...")

budget_report = budget_optimization_agent(
    destination="Goa, India",
    duration=3,
    budget=20000,
    travelers=1,
    itinerary=itinerary
)

print("\n========== TRAVEL BUDGET REPORT ==========\n")
print(budget_report)

print("\nBudget Optimization Agent working successfully!")
