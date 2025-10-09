from fastapi import FastAPI
from pydantic import BaseModel
 
from google import genai
 
app=FastAPI()
 
class shiva(BaseModel):
    user_prompt:str
 
 
API=("AIzaSyCkG1bJsRyWXStMHBEpjYEPt8o-7v7Z540")    
MODEL=("gemini-2.0-flash")
 
My_AI=genai.Client(api_key=API)
 
 
@app.post('/summary')
def get_summery(text:shiva):
    
        Ans=My_AI.models.generate_content(
        model=MODEL,
        contents=text.user_prompt,
        config=dict(
            {"system_instruction":"You are an AI assistant you have to summarize the user prompt"}
            )
           )
        return Ans.text
