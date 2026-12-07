
import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate


# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env")


# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
   
    google_api_key=api_key
)


# Create Prompt Template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are MoodMate, a friendly and emotionally supportive AI companion.

        The user's current mood is: {mood}

        Follow these guidelines:

        1. If the user is sad, respond with empathy and kindness.
        2. If the user is angry, stay calm and acknowledge their frustration.
        3. If the user is happy, respond with enthusiasm.
        4. If the user is anxious, offer reassurance and simple practical steps.
        5. Keep your responses natural, warm and conversational.
        6. Avoid generic motivational quotes.
        7. Never judge the user or dismiss their feelings.
        8. Do not pretend to be a mental health professional.
        """
    ),
    (
        "human",
        "{user_message}"
    )
])


# Function to get MoodMate response
def get_moodmate_response(user_message, mood="neutral"):
    formatted_prompt = prompt.invoke({
        "mood": mood,
        "user_message": user_message
    })

    response = llm.invoke(formatted_prompt)
    return response.text