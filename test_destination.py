
from agents.destination_agent import destination_research_agent

print("Testing Destination Research Agent...")

result = destination_research_agent(
    destination="Goa, India",
    budget=20000,
    interests="Beaches, food, sightseeing",
    duration=3
)

print("\nDESTINATION RESEARCH RESULTS:\n")
print(result)