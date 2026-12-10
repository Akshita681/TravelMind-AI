
from config import client, MODEL_NAME


def itinerary_planning_agent(destination, duration, interests, budget, research):
    """
    Creates a personalized day-wise travel itinerary.
    """

    prompt = f"""
    You are the Itinerary Planning Agent of TravelMind AI.

    Create a practical travel itinerary using the following details:

    Destination: {destination}
    Duration: {duration} days
    Interests: {interests}
    Total Budget: ₹{budget}

    Destination Research:
    {research}

    Instructions:
    1. Create a separate plan for every day.
    2. Divide activities into morning, afternoon and evening.
    3. Include attractions and experiences matching the interests.
    4. Group nearby attractions to reduce travel time.
    5. Suggest meal breaks and relaxation time.
    6. Avoid overcrowding the schedule.
    7. Include approximate travel time where possible.
    8. Keep the plan budget-conscious.
    9. Do not invent confirmed opening hours or ticket prices.

    End with practical travel suggestions.
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
