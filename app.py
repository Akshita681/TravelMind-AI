
import streamlit as st
from agents.orchestrator import run_travel_planner

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="TravelMind AI | Smart Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: linear-gradient(180deg, #f0fdfa 0%, #f8fafc 45%, #ffffff 100%);
}

/* Hide default Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

/* Main content width */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #0f766e, #0891b2);
    padding: 42px 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 30px;
    box-shadow: 0 10px 30px rgba(15, 118, 110, 0.15);
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #e0f2fe;
    font-size: 17px;
    margin-bottom: 0;
}

/* Section headings */
.section-heading {
    color: #115e59;
    font-size: 25px;
    font-weight: 750;
    margin-top: 20px;
    margin-bottom: 15px;
}

/* Feature cards */
.feature-card {
    background: white;
    border: 1px solid #ccfbf1;
    border-radius: 16px;
    padding: 20px;
    min-height: 135px;
    box-shadow: 0 4px 15px rgba(15, 118, 110, 0.05);
}

.feature-card h3 {
    color: #0f766e;
    font-size: 18px;
}

.feature-card p {
    color: #475569;
    font-size: 14px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #0f766e, #0891b2);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #115e59, #0e7490);
    color: white;
    border: none;
}

/* Form styling */
div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border: 1px solid #ccfbf1;
    border-radius: 18px;
    box-shadow: 0 5px 20px rgba(15, 118, 110, 0.06);
}

/* Input fields */
div[data-baseweb="input"],
div[data-baseweb="select"] {
    border-radius: 9px;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    background: #e6fffa;
    border-radius: 10px;
    padding: 12px 20px;
    color: #115e59;
    font-weight: 650;
}

.stTabs [aria-selected="true"] {
    background: #0f766e !important;
    color: white !important;
}

/* Report cards */
.report-box {
    background: white;
    border: 1px solid #d1fae5;
    border-radius: 15px;
    padding: 22px;
    margin-top: 15px;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    padding: 30px 0 10px 0;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>✈️ TravelMind AI</h1>
    <p>Your intelligent travel companion. Discover destinations,
    plan memorable journeys and optimize your travel budget
    with the power of AI.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# FEATURES
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">🌟 Your AI Travel Team</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

features = [
    ("📍", "Destination Research", "Discover attractions, hidden gems and local experiences."),
    ("🗓️", "Smart Itinerary", "Get personalized day-wise travel schedules."),
    ("💰", "Budget Optimizer", "Estimate expenses and find ways to save money."),
    ("✅", "Travel Validator", "Identify planning issues and improve feasibility.")
]

for column, feature in zip([col1, col2, col3, col4], features):
    with column:
        st.markdown(f"""
        <div class="feature-card">
            <h3>{feature[0]} {feature[1]}</h3>
            <p>{feature[2]}</p>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# TRIP PLANNING FORM
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">🌍 Plan Your Next Adventure</div>',
    unsafe_allow_html=True
)

with st.form("travel_form"):

    col1, col2 = st.columns(2)

    with col1:
        destination = st.text_input(
            "📍 Destination",
            placeholder="Example: Goa, India"
        )

        budget = st.number_input(
            "💰 Total Budget (₹)",
            min_value=1000,
            max_value=1000000,
            value=20000,
            step=1000
        )

        duration = st.number_input(
            "🗓️ Trip Duration (Days)",
            min_value=1,
            max_value=30,
            value=3
        )

    with col2:
        travelers = st.number_input(
            "👥 Number of Travelers",
            min_value=1,
            max_value=20,
            value=1
        )

        interests = st.multiselect(
            "❤️ Your Travel Interests",
            [
                "Beaches",
                "Food",
                "Sightseeing",
                "Adventure",
                "Shopping",
                "Nature",
                "History",
                "Nightlife",
                "Culture"
            ],
            default=["Beaches", "Food", "Sightseeing"]
        )

    submitted = st.form_submit_button(
        "✈️ Generate My Travel Plan",
        use_container_width=True
    )


# --------------------------------------------------
# GENERATE TRAVEL PLAN
# --------------------------------------------------

if submitted:

    if not destination.strip():
        st.error("Please enter your destination.")

    elif not interests:
        st.error("Please select at least one travel interest.")

    else:

        try:
            with st.spinner(
                "🤖 Your AI travel agents are working together. "
                "Please wait..."
            ):

                result = run_travel_planner(
                    destination=destination.strip(),
                    budget=int(budget),
                    duration=int(duration),
                    travelers=int(travelers),
                    interests=", ".join(interests)
                )

            st.session_state["travel_result"] = result
            st.session_state["trip_details"] = {
                "destination": destination.strip(),
                "budget": int(budget),
                "duration": int(duration),
                "travelers": int(travelers)
            }

            st.success("🎉 Your personalized travel plan is ready!")

        except Exception as error:
            st.error("Unable to generate your travel plan. Please try again.")
            st.caption(f"Technical details: {error}")


# --------------------------------------------------
# DISPLAY GENERATED RESULTS
# --------------------------------------------------

if "travel_result" in st.session_state:

    result = st.session_state["travel_result"]
    details = st.session_state["trip_details"]

    st.divider()

    st.markdown(
        '<div class="section-heading">🧳 Your Travel Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"### 📍 {details['destination']}")

    # Summary metrics
    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric(
            "Total Budget",
            f"₹{details['budget']:,}"
        )

    with m2:
        st.metric(
            "Trip Duration",
            f"{details['duration']} Days"
        )

    with m3:
        st.metric(
            "Travelers",
            details["travelers"]
        )

    st.markdown("")

    # Four agent reports in separate tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📍 Destination Research",
        "🗓️ Itinerary",
        "💰 Budget Report",
        "✅ Validation"
    ])

    with tab1:
        st.markdown("### 📍 Destination Research")
        st.caption("Insights and recommendations from your research agent.")

        with st.container(border=True):
            st.markdown(result["research"])

    with tab2:
        st.markdown("### 🗓️ Personalized Itinerary")
        st.caption("Your day-wise travel plan.")

        with st.container(border=True):
            st.markdown(result["itinerary"])

    with tab3:
        st.markdown("### 💰 Budget Optimization")
        st.caption("Estimated expenses and money-saving recommendations.")

        with st.container(border=True):
            st.markdown(result["budget_report"])

    with tab4:
        st.markdown("### ✅ Travel Plan Validation")
        st.caption("Feasibility checks and suggested improvements.")

        with st.container(border=True):
            st.markdown(result["validation"])

    # Download report
    report = f"""
TRAVELMIND AI - PERSONALIZED TRAVEL REPORT

Destination: {details['destination']}
Duration: {details['duration']} days
Travelers: {details['travelers']}
Total Budget: INR {details['budget']}

========================================
DESTINATION RESEARCH
========================================

{result['research']}

========================================
PERSONALIZED ITINERARY
========================================

{result['itinerary']}

========================================
BUDGET OPTIMIZATION
========================================

{result['budget_report']}

========================================
TRAVEL VALIDATION
========================================

{result['validation']}

========================================
Generated by TravelMind AI
Note: All prices and travel details are estimates.
Verify current information before booking.
"""

    st.divider()

    st.download_button(
        label="📥 Download Complete Travel Report",
        data=report,
        file_name="TravelMind_AI_Travel_Report.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.caption(
        "TravelMind AI uses specialized AI agents to assist with "
        "travel research, itinerary planning, budget estimation "
        "and travel validation."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    ✈️ TravelMind AI | Powered by Gemini AI<br>
    Intelligent Planning • Smarter Budgets • Better Journeys
</div>
""", unsafe_allow_html=True)
