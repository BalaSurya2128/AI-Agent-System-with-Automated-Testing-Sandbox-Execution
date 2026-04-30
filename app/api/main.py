from fastapi import FastAPI
from pydantic import BaseModel
from app.graph import graph
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import re

app = FastAPI()

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Request model
class RequestModel(BaseModel):
    input: str


# 🔥 SAFE math evaluator
def safe_calculate(expression: str):
    try:
        if not re.match(r'^[0-9+\-*/().\s]+$', expression):
            return "Invalid expression"
        return str(eval(expression))
    except Exception:
        return "Calculation error"


# 🔥 SIMPLE PYTHON PRINT HANDLER
def handle_print(code: str):
    try:
        expression = code.replace("print(", "").rstrip(")")
        return str(eval(expression))
    except Exception:
        return "Execution error"


# ✅ SMART ROUTED API
@app.post("/run-agent")
def run_agent(req: RequestModel):
    user_input = req.input.strip().lower()

    try:
        # 🟢 1. Math (NO LLM)
        if user_input.startswith("calculate"):
            expression = user_input.replace("calculate", "").strip()
            return {"response": safe_calculate(expression)}

        # 🟢 2. Python print (NO LLM)
        if user_input.startswith("print"):
            return {"response": handle_print(user_input)}

        # 🔴 3. Agent (Graph)
        state = graph.invoke({
            "input": req.input,
            "current_step": req.input
        })

        # 🔥 FIX: extract actual result from state
        output = state.get("result")

        return {"response": output}

    except Exception as e:
        return {"error": str(e)}


# ✅ Mount frontend LAST
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")