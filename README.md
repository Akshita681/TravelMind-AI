# ✈️ TravelMind AI – Multi-Agent Intelligent Travel Planner

TravelMind AI is an AI-powered travel planning application that helps users research destinations, generate personalized itineraries, estimate travel expenses, and review travel plans through a team of specialized AI agents.

Built with Python, Streamlit, and Google's Gemini API, the application brings multiple travel-planning tasks together in one interactive dashboard.

## 🌟 Features

- **Destination Research Agent:** Recommends attractions, local experiences, activities, and practical travel tips based on the user's interests.
- **Itinerary Planning Agent:** Creates a day-wise travel itinerary with morning, afternoon, and evening activities.
- **Budget Optimization Agent:** Estimates expenses across accommodation, food, transportation, sightseeing, shopping, and emergency reserves.
- **Travel Validation Agent:** Reviews the itinerary and budget, highlights potential issues, and suggests improvements.
- **Multi-Agent Orchestration:** Coordinates the four specialized agents in sequence to generate a complete travel plan.
- **Interactive Web Interface:** Collects travel preferences and displays the generated reports in a Streamlit dashboard.
- **Report Download:** Allows users to download their generated travel plan.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit, HTML, CSS
- **Generative AI:** Google Gemini API
- **AI Integration:** Google GenAI SDK
- **Environment Management:** Python Virtual Environment, python-dotenv
- **Orchestration:** Python-based multi-agent orchestration

## 🧠 System Architecture

The application uses four specialized AI agents coordinated by a central orchestrator.

1. **User Input:** The user provides the destination, budget, trip duration, number of travelers, and interests.
2. **Destination Research:** The first agent researches the selected destination.
3. **Itinerary Planning:** The second agent uses the research to create a personalized itinerary.
4. **Budget Optimization:** The third agent estimates expenses and suggests budget improvements.
5. **Travel Validation:** The fourth agent reviews the generated itinerary and budget.
6. **Final Output:** The application displays the reports through the Streamlit dashboard.

## 📁 Project Structure

```text
TravelMind-AI/
│
├── agents/
│   ├── __init__.py
│   ├── destination_agent.py
│   ├── itinerary_agent.py
│   ├── budget_agent.py
│   ├── validation_agent.py
│   └── orchestrator.py
│
├── tools/
├── database/
├── utils/
├── tests/
├── data/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
│
├── test_gemini.py
├── test_destination.py
├── test_itinerary.py
├── test_budget.py
├── test_validation.py
└── test_orchestrator.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/TravelMind-AI.git
cd TravelMind-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace `your_gemini_api_key` with your own Gemini API key.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Testing

Individual agent components and the complete orchestration workflow can be tested using the provided Python test scripts.

```bash
python test_gemini.py
python test_destination.py
python test_itinerary.py
python test_budget.py
python test_validation.py
python test_orchestrator.py
```

These scripts make API calls and require a valid `.env` configuration.

## ⚠️ Important Notes

- The generated destination information, itineraries, and budget breakdowns are AI-generated suggestions.
- Expense amounts are estimates, not verified live prices.
- Opening hours, transportation details, ticket prices, and availability should be checked before travelling.
- A valid Google Gemini API key is required to use the AI features.
- Keep your API key private. Never upload your `.env` file to GitHub.

## 🚀 Future Enhancements

- Live weather and destination information integration.
- Interactive maps and route planning.
- More accurate programmatic budget calculations.
- Travel history and saved itineraries.
- Hotel and transportation recommendations.

## 👩‍💻 Author

**Kamlae Akshita**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: [Akshita681](https://github.com/Akshita681)

---

*TravelMind AI – Plan smarter. Travel better.*