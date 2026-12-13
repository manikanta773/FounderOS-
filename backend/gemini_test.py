import google.generativeai as genai

genai.configure(
    api_key="AQ.Ab8RN6Jr8Z7mONuR6ztcmj0ZPpDzw0FuddAVr6YR2u8WbVyuBA"
)

model = genai.GenerativeModel(
    "models/gemini-3.5-flash-lite"
)

response = model.generate_content(
    "Give startup advice for a company with low revenue and few customers."
)

print(response.text)