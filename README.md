🚀 AI Agent System with Sandbox Execution & Automated Testing

A production-grade AI Agent system that combines intelligent reasoning, tool-based execution, automated validation, and secure sandbox environments.
Built using LangGraph, FastAPI, and Azure OpenAI, this project demonstrates how modern AI agents operate in real-world systems.

📌 Overview

This system implements a modular AI Agent architecture capable of:

Understanding user queries
Planning actions using LLM reasoning
Executing tasks via tools
Validating outputs automatically
Running securely in sandboxed environments

It mimics real-world agent pipelines used in advanced AI systems.

🎯 Objectives
Build a scalable AI agent architecture
Ensure secure execution via sandboxing
Enable automated testing (zero manual QA)
Demonstrate tool-based AI execution
Provide production-ready API system

🧠 Core Concepts
🤖 What is an AI Agent?

An AI Agent is an intelligent system that:

Interprets input
Makes decisions
Executes actions
Returns meaningful results
🧩 Agent Architecture (Planner–Worker Model)
Planner → Worker → Tools
Component	Responsibility
Planner	Decides what action to take
Worker	Executes the action
Tools	Perform real-world tasks
🏗️ System Architecture
Client (UI / Test Runner)
        ↓
FastAPI (API Layer)
        ↓
LangGraph (Agent Orchestrator)
        ↓
Planner (Reasoning Engine)
        ↓
Worker (Execution Engine)
        ↓
Tools (Calculator / Search / Python)
        ↓
Result
        ↓
Validator (Testing System)
🔄 Execution Flow (Step-by-Step)
Client sends request
FastAPI receives request
Agent is triggered via LangGraph
Planner analyzes input
Worker executes tools
Result is generated
Validator verifies output
Response returned to client
🔗 Agent Communication

This system follows agent-to-agent communication:

Planner → Worker
Decision → Execution

This mimics real-world systems like:

Manager Agent → Execution Agent
LLM → Tool Execution Layer
⚙️ Tool-Based Execution
🔧 Available Tools
🧮 Calculator
🌐 Search
🐍 Python Execution
🧠 Key Principle

LLM = Thinking
Tools = Doing

LLMs cannot execute real tasks, so tools handle actual computation.

🐳 Sandbox Execution
🔒 Why Sandbox?

Without sandbox:

User Input → Direct Execution ❌ (Unsafe)

With sandbox:

User Input → Isolated Environment ✅ 
🐳 Docker Sandbox (Backend Execution)
Features:
Isolated environment
Dependency consistency
Secure execution
Production-ready
Setup
FROM python:3.12
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["uvicorn", "app.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
Build & Run
docker build -t ai-agent .
docker run -p 8000:8000 ai-agent
🌐 Pyodide Sandbox (Browser Execution)
What is Pyodide?
Runs Python inside browser using WebAssembly
No backend required
Fully sandboxed
Use Cases:
Frontend demos
Safe execution
Lightweight environments
⚖️ Docker vs Pyodide
Feature	Docker	Pyodide
Execution	Backend	Browser
Security	High	High
Performance	High	Medium
Use Case	Production	Demo/UI
🧪 Automated Testing System
🔥 Why Automated Testing?
Manual Testing	Automated Testing
Slow ❌	Fast ✅
Error-prone ❌	Reliable ✅
Not scalable ❌	Scalable ✅
🧪 Test Runner
python tests/test_runner.py
🔁 Testing Flow
Test Case → API → Agent → Output → Validator → PASS/FAIL
✅ Validation System
🟢 Simple Validator
String matching
Numeric extraction
Fast & free

🔴 LLM Validator
Semantic understanding
Context-aware validation
Uses Azure OpenAI
⚖️ Trade-Off
Validator	Cost	Accuracy
Simple	Free	Medium
LLM	Paid	High
🚀 Setup Instructions
1️⃣ Clone Repository
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Run FastAPI Server
uvicorn app.api.main:app --reload
4️⃣ Run Tests
python tests/test_runner.py
🔑 Environment Variables

Create a .env file:

AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_ENDPOINT=your_endpoint
AZURE_OPENAI_DEPLOYMENT=your_deployment

📂 Project Structure
app/
 ├── agents/
 │    ├── planner.py
 │    ├── worker.py
 ├── tools/
 │    ├── tools.py
 ├── api/
 │    ├── main.py
 ├── graph.py

tests/
 ├── test_runner.py
 ├── test_cases.py
 ├── validator.py
 
🔥 Industry-Level Features
✅ LangGraph-based agent orchestration
✅ Tool-driven execution pipeline
✅ Secure sandbox (Docker + Pyodide)
✅ Automated validation system
✅ API-first scalable architecture
✅ LLM-powered reasoning

🧠 Key Learnings
LLM is not an execution engine
Tools are required for real-world actions
Agents need structured orchestration
Automated testing is critical
Sandbox ensures system security

🚀 Future Enhancements
Multi-step reasoning agent
Memory (chat history / context)
Dynamic tool selection using LLM
Frontend UI (chat interface)
Kubernetes deployment
