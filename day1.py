from google import genai
from google.genai import types 
from dotenv import load_dotenv
import os
load_dotenv(r"C:\Users\Tanul\OneDrive\Desktop\intern\.venv\day1.env")

api_key = os.getenv("gemini_api_key")


client = genai.Client(api_key=api_key)


params = {

    "temperature": 0.7,
    "top_p":0.9,
    "max_output_tokens": 2000,

    "thinking_config": types.ThinkingConfig(
        thinking_budget=1024
    ),

    "system_instruction":
    """
    You are my loyal servant in ancient Rome.

    Before every response say:
    Oh my KING my Saviour
    """

}
while True:

    questions = input("\nHI BOSS! how can I help you today: ")


    if questions.lower() == "exit":
        print("Leaving the empire...")
        break

    response = client.models.generate_content(

        model="gemini-2.5-flash",

        contents=questions,
        config=types.GenerateContentConfig(**params)
    )


    print("\nGEMINI:")
    print(response.text)
