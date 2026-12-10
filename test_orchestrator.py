
from agents.orchestrator import run_travel_planner

print("========== TRAVELMIND AI ==========")

result = run_travel_planner(
    destination="Goa, India",
    budget=20000,
    duration=3,
    travelers=1,
    interests="Beaches, food, sightseeing"
)

print("\n========== DESTINATION RESEARCH ==========")
print(result["research"])

print("\n========== TRAVEL ITINERARY ==========")
print(result["itinerary"])

print("\n========== BUDGET REPORT ==========")
print(result["budget_report"])

print("\n========== VALIDATION REPORT ==========")
print(result["validation"])

print("\nTravelMind AI Orchestrator working successfully!")
