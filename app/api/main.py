from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.services.testcase_generator import generate_testcase
from fastapi.responses import PlainTextResponse

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.post("/generate-testcase",response_class=PlainTextResponse)
def generate(prompt_req: PromptRequest):
    try:
        test_case = generate_testcase(prompt_req.prompt)
        return {"test_case": test_case}
    except Exception as e:
        print(f"Error: {e}")  # This will print the full error in your terminal
        raise HTTPException(status_code=500, detail=str(e))
