import os 
import google.generativeai as genai 
from dotenv import load_dotenv

# Load API key
load_dotenv()
genai.configure(api_key="AIzaSyBDStbFS1wQY6oblFClHPRsMCQLFSwm4Yk")

# Create model with an instruction/personality
model = genai.GenerativeModel(
    "gemini-2.0-flash",
    system_instruction=(
        "You are a supportive and empathetic AI companion. "
        "Always respond in a warm, friendly, and emotionally engaging way. "
        "and adapt your tone to make conversations feel more human-like."
    )
)

def ask_gemini(question):
    response = model.generate_content(question)
    return response.text

if __name__ == "__main__":
    print("🤖 Gemini: Hi, How’s your day going?")
    while True:
        q = input("You: ")
        if q.lower() in ["exit","quit"]:
            print("🤖 Gemini: Take care, my friend! 💙")
            break
        print("🤖 Gemini:", ask_gemini(q))
