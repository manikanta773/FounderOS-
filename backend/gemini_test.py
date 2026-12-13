import google.generativeai as genai

genai.configure(
    api_key="YOUR_GEMINI_API_KEY"
)
model = genai.GenerativeModel(
    "models/gemini-3.5-flash-lite"
)

response = model.generate_content(
    "Give startup advice for a company with low revenue and few customers."
)

print(response.text)