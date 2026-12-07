# MoodMate – Emotion-Aware AI Companion

MoodMate is an AI-powered emotional support chatbot designed to provide empathetic, personalized conversations based on the user's selected mood.

It uses Google Gemini to generate natural responses and LangChain to structure mood-aware prompts, creating a more personalized conversational experience.

## Features

- **Mood-Based Conversations:** Choose between Happy, Sad, Anxious, Angry, and Neutral moods.
- **AI-Powered Responses:** Generates natural responses using Google Gemini.
- **Mood-Aware Prompting:** Uses LangChain to adapt responses according to the selected mood.
- **Interactive Chat Interface:** Clean and calming user interface.
- **REST API:** FastAPI backend connects the frontend with the AI model.

## Tech Stack

| Technology | Purpose |
|---|---|
| HTML | Structure |
| CSS | Styling |
| JavaScript | Frontend functionality |
| Python | Backend logic |
| FastAPI | API development |
| LangChain | Prompt management and LLM integration |
| Google Gemini | AI response generation |
| UV | Python package and environment management |

## Project Structure

```text
MoodMate/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── core.py
├── main.py
├── test_core.py
├── requirements.txt
├── pyproject.toml
├── uv.lock
└── .gitignore
```

## Getting Started

Follow these instructions to run the project locally.

### Prerequisites

- Python
- Git
- Visual Studio Code
- Google Gemini API key
- UV

### 1. Clone the Repository

```bash
git clone https://github.com/itsnehaabansal-git/MoodMate.git
cd MoodMate
```

### 2. Install UV

If UV is not already installed:

```bash
pip install uv
```

### 3. Install Dependencies

```bash
uv sync
```

This creates a virtual environment and installs the project dependencies.

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add your Gemini API key:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Generate your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Do not share your API key or commit the `.env` file to GitHub.

### 5. Start the Backend

Run the following command from the project root:

```bash
uv run python -m uvicorn main:app --reload
```

The backend will be available at:

`http://127.0.0.1:8000`

Keep the terminal running.

### 6. Start the Frontend

1. Open the project in Visual Studio Code.
2. Navigate to the `frontend` folder.
3. Open `index.html` using the Live Server extension.
4. The application will open in your browser.

Make sure the backend is running while using the frontend.

## How It Works

1. The user selects their current mood.
2. The user enters a message through the chat interface.
3. The frontend sends the message and selected mood to the FastAPI backend.
4. LangChain structures the prompt using the selected mood and user message.
5. Google Gemini processes the prompt and generates a response.
6. The backend returns the response to the frontend, where it is displayed in the chat interface.
