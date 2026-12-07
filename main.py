
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from core import get_moodmate_response

# Create FastAPI application
app = FastAPI()

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Define the data coming from frontend
class ChatRequest(BaseModel):
    user_message: str
    mood: str = "neutral"


# Create an API endpoint
@app.post("/chat")
def chat(request: ChatRequest):

    response = get_moodmate_response(
        user_message=request.user_message,
        mood=request.mood
    )

    return {"response": response}
