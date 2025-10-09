from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai

app = FastAPI()

class Raju(BaseModel):
    user_prompt: str

API = "AIzaSyCkG1bJsRyWXStMHBEpjYEPt8o-7v7Z540"
MODEL = "gemini-2.5-flash"


genai.configure(api_key=API)


model = genai.GenerativeModel(
    model_name=MODEL,
    system_instruction="You are a medical AI assistant and must give detailed medical descriptions for entities from the user's prompt."
)

@app.post("/entity")
def get_entity(raju: Raju):
    response = model.generate_content(raju.user_prompt)
    return {"response": response.text}
