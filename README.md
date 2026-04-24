
# AI Business Generator (CrewAI + FastAPI)

Generate a complete **business-in-a-box** using AI agents.  
Input a simple idea like:

> "I want to start a laundry business"

And get:
- Market research
- Pricing strategy
- Competitor analysis
- Target customers
- Business opportunities

Supports:
- CrewAI agents
- Location-aware insights (IP + MCP tools)
- MCP (Model Context Protocol) for real-world data access

---

# Tech Stack

- **FastAPI** – Backend API
- **ReactJS** - Frontend
- **CrewAI** – Multi-agent orchestration
- **OpenAI (GPT-4o / GPT-4o-mini)** – LLM
- **Python** – Core language

---


---

# ⚙️ Setup

## 1. Clone the repository

```bash
git clone https://github.com/steve602/business-ai-agent.git
cd business-ai-agent/backend
```
## 2. Create virtual env

python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Activate (Mac/Linux)
source .venv/bin/activate

## 3. Install dependancies

uv add -r requirements.txt

## 4.Run the application

npm run dev

## Sample inputs


![Alt text](static/qa.PNG)

![Alt text](static/qb.PNG)

![Alt text](static/qc.PNG)

![Alt text](static/qd.PNG)
