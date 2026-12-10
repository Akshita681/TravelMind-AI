
from config import client, MODEL_NAME


def destination_research_agent(destination, budget, interests, duration):
    """
    Researches a destination based on the traveler's preferences.
    """

    prompt = f"""
    You are the Destination Research Agent of TravelMind AI.

    Research the following travel request:

    Destination: {destination}
    Total Budget: {budget}
    Interests: {interests}
    Trip Duration: {duration} days

    Provide:
    1. Popular tourist attractions.
    2. Hidden gems and local experiences.
    3. Recommended activities based on interests.
    4. Best areas to explore.
    5. Approximate local transportation options.
    6. Important travel tips.

    Keep the recommendations practical and concise.

    Do not invent current prices, opening hours, or availability.
    Clearly label estimates and information that needs verification.
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
