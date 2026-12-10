
from config import client, MODEL_NAME

print("Connecting to Gemini...")

response = client.models.generate_content(
    model=MODEL_NAME,
    contents="Introduce yourself in one sentence as a travel planning AI."
)

print("\nGemini Response:")
print(response.text)
print("\nGemini connection successful!")
