from langchain_openai import AzureChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()


def planner(state):
    user_input = state["input"]

    try:
        llm = AzureChatOpenAI(
            azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            api_version="2024-02-15-preview",
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            temperature=0
        )

        plan = llm.invoke(f"Break this into steps: {user_input}")

        return {
            **state,   # 🔥 CRITICAL FIX
            "plan": plan.content,
            "current_step": user_input
        }

    except Exception as e:
        print("⚠️ Planner failed:", e)

        return {
            **state,   # 🔥 STILL REQUIRED
            "plan": "Fallback plan",
            "current_step": user_input
        }