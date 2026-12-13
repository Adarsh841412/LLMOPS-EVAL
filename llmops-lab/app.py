from fastapi import FastAPI , HTTPException 
from pydantic import BaseModel 


from llm import ask_llm 

app = FastAPI(
    title="Llmops lab",
    version="1.0.0"
)

class AskRequest(BaseModel):
    question:str 

class AskResponse(BaseModel):
    answer:str 
    model:str 
    latency_ms:float 




@app.get("/")
def root():
    return {
        "message":"Llmops lab api is running"
    }



@app.post("/ask",response_model=AskResponse)
def ask(request:AskRequest):
    try :
       return  ask_llm(request.question)

    except Exception as exc:
        raise HTTPException(
            status_code = 500 ,
            detail = str(exc)
        )    