
from config import client, MODEL_NAME


def travel_validation_agent(destination, duration, budget, travelers, itinerary, budget_report):
    """
    Reviews the itinerary and budget for potential travel-planning issues.
    """

    prompt = f"""
    You are the Travel Validation Agent of TravelMind AI.

    Review the following travel plan and identify potential issues.

    Destination: {destination}
    Trip Duration: {duration} days
    Total Budget: ₹{budget}
    Number of Travelers: {travelers}

    Generated Itinerary:
    {itinerary}

    Generated Budget Report:
    {budget_report}

    Validate the plan using these criteria:

    1. Duration Check:
       - Check whether activities fit within the trip duration.
       - Identify overcrowded days or unrealistic schedules.

    2. Budget Check:
       - Check whether estimated expenses fit within the allocated budget.
       - Highlight any budget deficit or insufficient emergency reserve.

    3. Travel Feasibility:
       - Identify activities that may require excessive travel.
       - Suggest grouping nearby attractions where appropriate.

    4. Completeness:
       - Check whether meal breaks, rest periods and transportation
         have been considered.
       - Identify important missing travel considerations.

    5. Recommendations:
       - Suggest practical improvements.
       - Mention information that needs verification before travel.

    IMPORTANT:
    - Do not claim to verify live prices, opening hours or availability.
    - Do not invent confirmed bookings.
    - Clearly distinguish potential issues from confirmed facts.

    Return the results in this format:

    TRAVEL PLAN VALIDATION REPORT

    Overall Assessment:
    Duration Review:
    Budget Review:
    Travel Feasibility:
    Missing Considerations:
    Recommended Improvements:
    Final Validation Status:
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
