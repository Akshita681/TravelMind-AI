
from agents.validation_agent import travel_validation_agent

destination = "Goa, India"
budget = 20000
duration = 3
travelers = 1

itinerary = """
Day 1: Visit Calangute Beach, Baga Beach and Fort Aguada.
Day 2: Explore Old Goa churches, Panaji and Fontainhas.
Day 3: Visit Chapora Fort and enjoy a beach sunset.
Include meal breaks and local transportation.
"""

budget_report = """
Estimated Accommodation: ₹6,000
Estimated Food: ₹4,500
Estimated Transportation: ₹2,000
Estimated Sightseeing: ₹2,100
Estimated Miscellaneous: ₹1,500
Emergency Reserve: ₹2,000

Estimated Total: ₹18,100
Remaining Budget: ₹1,900
"""

print("Validating travel plan...", flush=True)

validation = travel_validation_agent(
    destination,
    duration,
    budget,
    travelers,
    itinerary,
    budget_report
)

print("\n========== TRAVEL VALIDATION REPORT ==========\n")
print(validation)

print("\nTravel Validation Agent working successfully!")
