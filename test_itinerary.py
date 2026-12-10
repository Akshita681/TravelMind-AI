
from agents.destination_agent import destination_research_agent
from agents.itinerary_agent import itinerary_planning_agent

print("Generating destination research...")

research = destination_research_agent(
    destination="Goa, India",
    budget=20000,
    interests="Beaches, food, sightseeing",
    duration=3
)

print("\nGenerating travel itinerary...")

itinerary = itinerary_planning_agent(
    destination="Goa, India",
    duration=3,
    interests="Beaches, food, sightseeing",
    budget=20000,
    research=research
)

print("\n========== YOUR TRAVEL ITINERARY ==========\n")
print(itinerary)

print("\nItinerary Agent working successfully!")
