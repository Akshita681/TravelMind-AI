
import time

from google.genai.errors import ServerError

from agents.destination_agent import destination_research_agent
from agents.itinerary_agent import itinerary_planning_agent
from agents.budget_agent import budget_optimization_agent
from agents.validation_agent import travel_validation_agent


def run_agent_with_retry(agent_function, agent_name, **kwargs):
    """Retry an agent when Gemini temporarily returns a 503 error."""

    for attempt in range(1, 4):
        try:
            return agent_function(**kwargs)

        except ServerError as error:
            if attempt == 3:
                raise

            print(
                f"{agent_name} temporarily unavailable. "
                f"Retrying ({attempt}/2)...",
                flush=True
            )

            time.sleep(5 * attempt)


def run_travel_planner(destination, budget, duration, travelers, interests):

    print("\n[1/4] Destination Research Agent running...", flush=True)

    research = run_agent_with_retry(
        destination_research_agent,
        "Destination Research Agent",
        destination=destination,
        budget=budget,
        interests=interests,
        duration=duration
    )

    print("\n[2/4] Itinerary Planning Agent running...", flush=True)

    itinerary = run_agent_with_retry(
        itinerary_planning_agent,
        "Itinerary Planning Agent",
        destination=destination,
        duration=duration,
        interests=interests,
        budget=budget,
        research=research
    )

    print("\n[3/4] Budget Optimization Agent running...", flush=True)

    budget_report = run_agent_with_retry(
        budget_optimization_agent,
        "Budget Optimization Agent",
        destination=destination,
        duration=duration,
        budget=budget,
        travelers=travelers,
        itinerary=itinerary
    )

    print("\n[4/4] Travel Validation Agent running...", flush=True)

    validation = run_agent_with_retry(
        travel_validation_agent,
        "Travel Validation Agent",
        destination=destination,
        duration=duration,
        budget=budget,
        travelers=travelers,
        itinerary=itinerary,
        budget_report=budget_report
    )

    return {
        "destination": destination,
        "research": research,
        "itinerary": itinerary,
        "budget_report": budget_report,
        "validation": validation
    }
