
from core import get_moodmate_response

message = "I studied all day but I still feel like I am not making progress."

response = get_moodmate_response(
    user_message=message,
    mood="sad"
)

print("MoodMate:", response)
