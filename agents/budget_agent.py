
from config import client, MODEL_NAME


def budget_optimization_agent(destination, duration, budget, travelers, itinerary):
    """
    Estimates travel expenses and suggests budget optimizations.
    """

    prompt = f"""
    You are the Budget Optimization Agent of TravelMind AI.

    Analyze the travel plan and prepare a detailed estimated budget.

    Destination: {destination}
    Duration: {duration} days
    Total Budget: ₹{budget}
    Number of Travelers: {travelers}

    Travel Itinerary:
    {itinerary}

    Prepare a budget report with these categories:

    1. Accommodation
    2. Food and Dining
    3. Local Transportation
    4. Sightseeing and Activities
    5. Shopping and Miscellaneous
    6. Emergency Reserve

    Requirements:
    - Give estimated costs in Indian Rupees (INR).
    - Show the estimated cost for each category.
    - Calculate the estimated total expenditure.
    - Calculate the remaining budget or budget deficit.
    - Suggest practical ways to reduce expenses.
    - Recommend a reasonable allocation for each category.
    - Consider the number of travelers and trip duration.
    - Clearly distinguish estimates from verified prices.
    - Do not claim that the budget is guaranteed to be sufficient.

    End with a clear budget summary.
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
